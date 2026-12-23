from app.schemas.enums import Importance, Urgency


IMPORTANCE_DEFINITIONS: dict[Importance, str] = {
    Importance.HIGH: (
        "Emails with significant professional, academic, "
        "financial, legal, personal or security consequences."
    ),

    Importance.MEDIUM: (
        "Emails relevant to routine responsibilities, "
        "ongoing work, coordination or useful information."
    ),

    Importance.LOW: (
        "Emails with limited consequences, optional "
        "engagement or low informational value."
    ),
}
URGENCY_DEFINITIONS: dict[Urgency, str] = {
    Urgency.CRITICAL: (
        "An immediate emergency or a pending required "
        "action that is overdue or due within 6 hours."
    ),

    Urgency.HIGH: (
        "A pending required action due in more than "
        "6 hours and within 48 hours, or another "
        "clearly time-sensitive situation."
    ),

    Urgency.NORMAL: (
        "A pending required action due in more than "
        "48 hours and within 7 days, or routine "
        "action requiring timely attention."
    ),

    Urgency.LOW: (
        "A required action due in more than 7 days "
        "or an email with no time-sensitive requirement."
    ),
}
PRIORITY_RULES: tuple[str, ...] = (
    "Evaluate importance and urgency independently.",

    "Determine importance using the consequences "
    "of ignoring or missing the email.",

    "Determine urgency using the reference time, "
    "required actions and actual time constraints.",

    "Do not assign high importance solely because "
    "of the sender or email category.",

    "Do not assign high urgency solely because "
    "the email uses words such as urgent or ASAP.",

    "Do not treat promotional countdowns as urgent "
    "unless a genuine recipient obligation exists.",

    "Do not invent deadlines or timestamps "
    "to justify an urgency classification.",

    "A scheduled event alone does not imply "
    "that immediate action is required.",

    "Do not treat completed actions as pending "
    "or overdue obligations.",

    "Active security incidents or operational "
    "emergencies may require CRITICAL urgency "
    "without an explicit deadline.",

    "When timing is ambiguous, use available "
    "evidence without inventing an exact deadline.",
)
def build_priority_policy() -> str:
    importance = "\n".join(
        f"- {level.value}: {description}"
        for level, description
        in IMPORTANCE_DEFINITIONS.items()
    )

    urgency = "\n".join(
        f"- {level.value}: {description}"
        for level, description
        in URGENCY_DEFINITIONS.items()
    )

    rules = "\n".join(
        f"- {rule}"
        for rule in PRIORITY_RULES
    )

    return (
        "IMPORTANCE DEFINITIONS:\n"
        f"{importance}\n\n"
        "URGENCY DEFINITIONS:\n"
        f"{urgency}\n\n"
        "PRIORITY CLASSIFICATION RULES:\n"
        f"{rules}"
    )