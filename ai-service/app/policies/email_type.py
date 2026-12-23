from app.schemas.enums import EmailType


EMAIL_TYPE_DEFINITIONS: dict[EmailType, str] = {
    EmailType.RESPONSE_REQUIRED: (
        "The recipient is expected to reply, confirm, "
        "approve through a response or answer a question."
    ),

    EmailType.ACTION_REQUIRED: (
        "The recipient must perform an action other "
        "than sending a response."
    ),

    EmailType.DEADLINE: (
        "A relevant deadline exists without an explicit "
        "required action or response from the recipient."
    ),

    EmailType.EVENT: (
        "The email communicates a relevant scheduled "
        "event without a higher-priority requirement."
    ),

    EmailType.INFORMATIONAL: (
        "The email provides information without a "
        "higher-priority classification condition."
    ),
}
EMAIL_TYPE_PRECEDENCE: tuple[EmailType, ...] = (
    EmailType.RESPONSE_REQUIRED,
    EmailType.ACTION_REQUIRED,
    EmailType.DEADLINE,
    EmailType.EVENT,
    EmailType.INFORMATIONAL,
)
ACTIONABILITY_RULES: tuple[str, ...] = (
    "Select exactly one primary email type using "
    "the defined precedence order.",

    "Select the first applicable type in the "
    "precedence order.",

    "Set isActionable to true only when the recipient "
    "has a genuine pending action or response.",

    "Set responseRequired to true when the recipient "
    "is expected to send a response.",

    "If responseRequired is true, isActionable "
    "must also be true.",

    "If actionItems contains any required actions, "
    "isActionable must be true.",

    "Do not treat optional promotional engagement "
    "as a required action.",

    "Do not treat completed actions as pending actions.",

    "Do not assume every deadline or event requires "
    "recipient action.",

    "Preserve all relevant deadline, event and action "
    "details regardless of the selected primary type.",

    "Do not invent actions or response requirements "
    "unsupported by the email.",
)
def build_email_type_policy() -> str:
    definitions = "\n".join(
        f"- {email_type.value}: {description}"
        for email_type, description
        in EMAIL_TYPE_DEFINITIONS.items()
    )

    precedence = "\n".join(
        f"{index}. {email_type.value}"
        for index, email_type
        in enumerate(EMAIL_TYPE_PRECEDENCE, start=1)
    )

    rules = "\n".join(
        f"- {rule}"
        for rule in ACTIONABILITY_RULES
    )

    return (
        "EMAIL TYPE DEFINITIONS:\n"
        f"{definitions}\n\n"
        "EMAIL TYPE PRECEDENCE:\n"
        f"{precedence}\n\n"
        "ACTIONABILITY RULES:\n"
        f"{rules}"
    )