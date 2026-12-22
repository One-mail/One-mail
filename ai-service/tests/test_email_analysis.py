import json

import pytest
from pydantic import ValidationError

from app.schemas.email_analysis import EmailAnalysis
from app.schemas.components import (
    Deadline,
    EmailEvent,
    ActionItem
)
from app.schemas.enums import Importance


@pytest.fixture
def valid_payload():
    return {
        "category": "Hiring",
        "importance": "HIGH",
        "urgency": "HIGH",
        "type": "response_required",
        "isActionable": True,
        "responseRequired": True,
        "shortSummary": "Interview invitation.",
        "fullSummary": "Confirm availability for the interview.",
        "reasonForAttention": "Confirmation required.",
        "actionRequired": "Confirm availability.",
        "senderContext": "Recruitment team",
        "deadline": {
            "dueAt": None,
            "confidence": "EXPLICIT",
            "verbatimText": "Before December 25, 2026"
        },
        "event": {
            "title": "Technical Interview",
            "start": "2026-12-28T11:00:00+05:30",
            "end": None,
            "location": None,
            "isAllDay": False
        },
        "actionItems": [
            {
                "text": "Confirm availability",
                "assignee": "Recipient",
                "dueDate": None
            }
        ]
    }


def validate(payload):
    return EmailAnalysis.model_validate_json(
        json.dumps(payload)
    )


def test_valid_analysis(valid_payload):
    analysis = validate(valid_payload)

    assert analysis.importance == Importance.HIGH
    assert analysis.isActionable is True
    assert analysis.event.title == "Technical Interview"
    assert len(analysis.actionItems) == 1


@pytest.mark.parametrize("field, value", [
    ("category", "Unknown"),
    ("importance", "EXTREMELY HIGH"),
    ("urgency", "URGENT"),
    ("type", "unknown_type"),
    ("isActionable", "true"),
    ("responseRequired", 1),
    ("shortSummary", ""),
    ("shortSummary", "   "),
    ("fullSummary", "   "),
    ("actionItems", {})
])
def test_invalid_fields(valid_payload, field, value):
    valid_payload[field] = value

    with pytest.raises(ValidationError):
        validate(valid_payload)


@pytest.mark.parametrize("field", [
    "category",
    "importance",
    "shortSummary",
    "event",
    "deadline",
    "actionItems"
])
def test_missing_required_fields(valid_payload, field):
    del valid_payload[field]

    with pytest.raises(ValidationError):
        validate(valid_payload)


def test_unexpected_field(valid_payload):
    valid_payload["unknownField"] = "unexpected"

    with pytest.raises(ValidationError):
        validate(valid_payload)


def test_response_requires_actionability(valid_payload):
    valid_payload["isActionable"] = False

    with pytest.raises(
        ValidationError,
        match="Response-required email must be actionable"
    ):
        validate(valid_payload)


def test_action_items_require_actionability(valid_payload):
    valid_payload["isActionable"] = False
    valid_payload["responseRequired"] = False

    with pytest.raises(
        ValidationError,
        match="Email containing action items must be actionable"
    ):
        validate(valid_payload)


def test_required_action_requires_actionability(valid_payload):
    valid_payload["isActionable"] = False
    valid_payload["responseRequired"] = False
    valid_payload["actionItems"] = []

    with pytest.raises(
        ValidationError,
        match="Email containing a required action must be actionable"
    ):
        validate(valid_payload)


def test_response_required_type(valid_payload):
    valid_payload["responseRequired"] = False

    with pytest.raises(
        ValidationError,
        match="Response-required type requires responseRequired"
    ):
        validate(valid_payload)


def test_action_required_type(valid_payload):
    valid_payload["type"] = "action_required"
    valid_payload["isActionable"] = False
    valid_payload["responseRequired"] = False
    valid_payload["actionItems"] = []
    valid_payload["actionRequired"] = None

    with pytest.raises(
        ValidationError,
        match="Action-required type must be actionable"
    ):
        validate(valid_payload)


def test_event_type_requires_event(valid_payload):
    valid_payload["type"] = "event"
    valid_payload["event"] = None

    with pytest.raises(
        ValidationError,
        match="Event type requires event details"
    ):
        validate(valid_payload)


def test_deadline_type_requires_deadline(valid_payload):
    valid_payload["type"] = "deadline"
    valid_payload["deadline"] = {
        "confidence": "NONE",
        "dueAt": None,
        "verbatimText": None
    }

    with pytest.raises(
        ValidationError,
        match="Deadline type requires deadline information"
    ):
        validate(valid_payload)


@pytest.mark.parametrize("payload", [
    {
        "confidence": "NONE",
        "verbatimText": "Tomorrow"
    },
    {
        "confidence": "EXPLICIT",
        "verbatimText": None
    },
    {
        "confidence": "INFERRED",
        "verbatimText": "   "
    },
    {
        "confidence": "EXPLICIT",
        "dueAt": "2026-12-25T10:00:00",
        "verbatimText": "December 25 at 10 AM"
    }
])
def test_invalid_deadlines(payload):
    with pytest.raises(ValidationError):
        Deadline.model_validate_json(json.dumps(payload))


@pytest.mark.parametrize("payload", [
    {
        "title": "Meeting",
        "start": "2026-12-28T12:00:00+05:30",
        "end": "2026-12-28T11:00:00+05:30",
        "isAllDay": False
    },
    {
        "title": "Meeting",
        "start": "2026-12-28T11:00:00",
        "isAllDay": False
    },
    {
        "title": "Meeting",
        "start": "2026-12-28T11:00:00+05:30",
        "isAllDay": True
    },
    {
        "title": "Meeting",
        "start": None,
        "end": "2026-12-28",
        "isAllDay": True
    },
    {
        "title": "Meeting",
        "start": "2026-12-28",
        "end": "2026-12-28T11:00:00+05:30",
        "isAllDay": False
    },
    {
        "title": "   ",
        "isAllDay": False
    },
    {
        "title": "Meeting",
        "isAllDay": "false"
    }
])
def test_invalid_events(payload):
    with pytest.raises(ValidationError):
        EmailEvent.model_validate_json(json.dumps(payload))


@pytest.mark.parametrize("payload", [
    {"text": ""},
    {"text": "   "},
    {"text": "Reply", "unknownField": True},
    {
        "text": "Reply",
        "dueDate": "2026-12-25T10:00:00"
    }
])
def test_invalid_action_items(payload):
    with pytest.raises(ValidationError):
        ActionItem.model_validate_json(json.dumps(payload))


def test_text_normalization(valid_payload):
    valid_payload["shortSummary"] = "  Interview invitation.  "
    valid_payload["senderContext"] = "   "
    valid_payload["actionItems"][0]["text"] = "  Confirm availability  "

    analysis = validate(valid_payload)

    assert analysis.shortSummary == "Interview invitation."
    assert analysis.senderContext is None
    assert analysis.actionItems[0].text == "Confirm availability"


def test_no_deadline():
    deadline = Deadline.model_validate_json("""
    {
        "confidence": "NONE",
        "dueAt": null,
        "verbatimText": null
    }
    """)

    assert deadline.dueAt is None


def test_date_only_deadline():
    deadline = Deadline.model_validate_json("""
    {
        "confidence": "EXPLICIT",
        "dueAt": null,
        "verbatimText": "Before December 25, 2026"
    }
    """)

    assert deadline.dueAt is None
    assert deadline.confidence.value == "EXPLICIT"


def test_all_day_event():
    event = EmailEvent.model_validate_json("""
    {
        "title": "Conference",
        "start": "2026-12-28",
        "end": "2026-12-29",
        "isAllDay": true
    }
    """)

    assert event.isAllDay is True
    assert event.start.isoformat() == "2026-12-28"


def test_informational_email(valid_payload):
    valid_payload.update({
        "type": "informational",
        "isActionable": False,
        "responseRequired": False,
        "actionRequired": None,
        "reasonForAttention": None,
        "shortSummary": "Company newsletter.",
        "fullSummary": "General company updates.",
        "deadline": {
            "confidence": "NONE",
            "dueAt": None,
            "verbatimText": None
        },
        "event": None,
        "actionItems": []
    })

    analysis = validate(valid_payload)

    assert analysis.isActionable is False
    assert analysis.actionItems == []
    assert analysis.event is None


def test_validation_repeatability(valid_payload):
    outputs = [
        validate(valid_payload).model_dump_json()
        for _ in range(10)
    ]

    assert len(set(outputs)) == 1


def test_json_round_trip(valid_payload):
    original = validate(valid_payload)

    serialized = original.model_dump_json()

    restored = EmailAnalysis.model_validate_json(serialized)

    assert original == restored