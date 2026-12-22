from enum import StrEnum


class EmailCategory(StrEnum):
    CLIENT = "Client"
    FINANCE = "Finance"
    HIRING = "Hiring"
    ENGINEERING = "Engineering"
    OPERATIONS = "Operations"
    LEGAL = "Legal"
    PERSONAL = "Personal"
    PROMOTIONS = "Promotions"
    GENERAL = "General"


class Importance(StrEnum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"


class Urgency(StrEnum):
    LOW = "LOW"
    NORMAL = "NORMAL"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"


class EmailType(StrEnum):
    ACTION_REQUIRED = "action_required"
    DEADLINE = "deadline"
    EVENT = "event"
    RESPONSE_REQUIRED = "response_required"
    INFORMATIONAL = "informational"


class DeadlineConfidence(StrEnum):
    EXPLICIT = "EXPLICIT"
    INFERRED = "INFERRED"
    NONE = "NONE"