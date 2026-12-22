from pydantic import ValidationError

from app.schemas.components import (
    Deadline,
    EmailEvent,
    ActionItem
)


# Test 1: Deadline
deadline = Deadline.model_validate_json("""
{
    "dueAt": null,
    "confidence": "EXPLICIT",
    "verbatimText": "Before December 25, 2026"
}
""")

print("\nDEADLINE:")
print(deadline.model_dump_json(indent=2))


# Test 2: Event
event = EmailEvent.model_validate_json("""
{
    "title": "Technical Interview",
    "start": "2026-12-28T11:00:00+05:30",
    "end": null,
    "location": null,
    "isAllDay": false
}
""")

print("\nEVENT:")
print(event.model_dump_json(indent=2))


# Test 3: Action item
action = ActionItem.model_validate_json("""
{
    "text": "Confirm interview availability",
    "assignee": "Recipient",
    "dueDate": null
}
""")

print("\nACTION ITEM:")
print(action.model_dump_json(indent=2))


# Test 4: Invalid data
try:
    EmailEvent.model_validate_json("""
    {
        "title": "Technical Interview",
        "isAllDay": "false"
    }
    """)

except ValidationError as error:
    print("\nINVALID DATA REJECTED:")
    print(error)