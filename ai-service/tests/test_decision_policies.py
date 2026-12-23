from app.schemas.enums import (
    EmailCategory,
    Importance,
    Urgency,
    EmailType,
)

from app.policies.category import build_category_policy

from app.policies.priority import build_priority_policy

from app.policies.email_type import (
    EMAIL_TYPE_PRECEDENCE,
    build_email_type_policy,
)
def test_category_policy_contains_all_categories():
    policy = build_category_policy()

    for category in EmailCategory:
        assert category.value in policy


def test_category_policy_is_deterministic():
    first = build_category_policy()
    second = build_category_policy()

    assert first == second


def test_category_policy_is_not_empty():
    policy = build_category_policy()

    assert isinstance(policy, str)
    assert policy.strip()
def test_priority_policy_contains_all_importance_levels():
    policy = build_priority_policy()

    for importance in Importance:
        assert importance.value in policy


def test_priority_policy_contains_all_urgency_levels():
    policy = build_priority_policy()

    for urgency in Urgency:
        assert urgency.value in policy


def test_priority_policy_is_deterministic():
    first = build_priority_policy()
    second = build_priority_policy()

    assert first == second


def test_priority_policy_is_not_empty():
    policy = build_priority_policy()

    assert isinstance(policy, str)
    assert policy.strip()
def test_email_type_policy_contains_all_types():
    policy = build_email_type_policy()

    for email_type in EmailType:
        assert email_type.value in policy


def test_email_type_precedence_is_correct():
    expected = (
        EmailType.RESPONSE_REQUIRED,
        EmailType.ACTION_REQUIRED,
        EmailType.DEADLINE,
        EmailType.EVENT,
        EmailType.INFORMATIONAL,
    )

    assert EMAIL_TYPE_PRECEDENCE == expected


def test_email_type_precedence_covers_all_types():
    assert set(EMAIL_TYPE_PRECEDENCE) == set(EmailType)


def test_email_type_precedence_has_no_duplicates():
    assert len(EMAIL_TYPE_PRECEDENCE) == len(
        set(EMAIL_TYPE_PRECEDENCE)
    )


def test_email_type_policy_is_deterministic():
    first = build_email_type_policy()
    second = build_email_type_policy()

    assert first == second


def test_email_type_policy_is_not_empty():
    policy = build_email_type_policy()

    assert isinstance(policy, str)
    assert policy.strip()   