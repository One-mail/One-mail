from typing import Self

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    field_validator,
    model_validator
)

from .enums import (
    EmailCategory,
    Importance,
    Urgency,
    EmailType,
    DeadlineConfidence
)

from .components import (
    Deadline,
    EmailEvent,
    ActionItem
)


class EmailAnalysis(BaseModel):

    model_config = ConfigDict(
        strict=True,
        extra="forbid"
    )

    # Classification
    category: EmailCategory
    importance: Importance
    urgency: Urgency
    type: EmailType

    # Actionability
    isActionable: bool
    responseRequired: bool

    # Summarization
    shortSummary: str = Field(min_length=1)
    fullSummary: str = Field(min_length=1)

    # Context and reasoning
    reasonForAttention: str | None
    actionRequired: str | None
    senderContext: str | None

    # Information extraction
    deadline: Deadline
    event: EmailEvent | None
    actionItems: list[ActionItem]

    @field_validator("shortSummary", "fullSummary")
    @classmethod
    def validate_summaries(cls, value: str) -> str:

        value = value.strip()

        if not value:
            raise ValueError("Summary cannot be blank")

        return value

    @field_validator(
        "reasonForAttention",
        "actionRequired",
        "senderContext"
    )
    @classmethod
    def normalize_optional_text(
        cls, value: str | None
    ) -> str | None:

        if value is None:
            return None

        return value.strip() or None

    @model_validator(mode="after")
    def validate_consistency(self) -> Self:

        if self.responseRequired and not self.isActionable:
            raise ValueError(
                "Response-required email must be actionable"
            )

        if self.actionItems and not self.isActionable:
            raise ValueError(
                "Email containing action items must be actionable"
            )

        if self.actionRequired and not self.isActionable:
            raise ValueError(
                "Email containing a required action must be actionable"
            )

        if self.type == EmailType.RESPONSE_REQUIRED:
            if not self.responseRequired:
                raise ValueError(
                    "Response-required type requires responseRequired"
                )

        if self.type == EmailType.ACTION_REQUIRED:
            if not self.isActionable:
                raise ValueError(
                    "Action-required type must be actionable"
                )

        if self.type == EmailType.EVENT:
            if self.event is None:
                raise ValueError(
                    "Event type requires event details"
                )

        if self.type == EmailType.DEADLINE:
            if self.deadline.confidence == DeadlineConfidence.NONE:
                raise ValueError(
                    "Deadline type requires deadline information"
                )

        return self