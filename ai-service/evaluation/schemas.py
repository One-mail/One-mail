
from datetime import datetime
from typing import Literal, Self

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    model_validator,
)

from app.schemas.enums import (
    EmailCategory,
    Importance,
    Urgency,
    EmailType,
)

from app.schemas.components import (
    Deadline,
    EmailEvent,
    ActionItem,
)


class EvaluationBaseModel(BaseModel):
    model_config = ConfigDict(
        strict=True,
        extra="forbid",
        str_strip_whitespace=True,
    )


class EmailInput(EvaluationBaseModel):
    sender: str = Field(min_length=1)
    subject: str
    body: str
    receivedAt: datetime
    referenceTime: datetime

    model_config = ConfigDict(
        str_strip_whitespace=False,
    )

    @model_validator(mode="after")
    def validate_temporal_context(self) -> Self:
        if self.receivedAt.utcoffset() is None:
            raise ValueError(
                "receivedAt must include timezone information"
            )

        if self.referenceTime.utcoffset() is None:
            raise ValueError(
                "referenceTime must include timezone information"
            )

        if (
            self.referenceTime.timestamp()
            < self.receivedAt.timestamp()
        ):
            raise ValueError(
                "referenceTime cannot be before receivedAt"
            )

        return self


class ExpectedAnalysis(EvaluationBaseModel):
    category: EmailCategory
    importance: Importance
    urgency: Urgency
    type: EmailType

    isActionable: bool
    responseRequired: bool

    deadline: Deadline
    event: EmailEvent | None

    actionItems: list[ActionItem]

    requiredSummaryFacts: list[str] = Field(
        min_length=1
    )

    forbiddenSummaryFacts: list[str] = Field(
        default_factory=list
    )

    @model_validator(mode="after")
    def validate_actionability(self) -> Self:
        if self.responseRequired and not self.isActionable:
            raise ValueError(
                "responseRequired implies isActionable"
            )

        if self.actionItems and not self.isActionable:
            raise ValueError(
                "Action items require isActionable"
            )

        if (
            self.type == EmailType.RESPONSE_REQUIRED
            and not self.responseRequired
        ):
            raise ValueError(
                "response_required type requires "
                "responseRequired"
            )

        if (
            self.type == EmailType.ACTION_REQUIRED
            and not self.isActionable
        ):
            raise ValueError(
                "action_required type requires isActionable"
            )

        if (
            self.type == EmailType.EVENT
            and self.event is None
        ):
            raise ValueError(
                "event type requires event information"
            )

        return self


class EvaluationCase(EvaluationBaseModel):
    id: str = Field(
        pattern=r"^E[0-9]{3,}$"
    )

    scenario: str = Field(min_length=1)

    tags: list[str] = Field(
        default_factory=list
    )

    email: EmailInput

    expected: ExpectedAnalysis

    notes: str | None = None


class EvaluationDataset(EvaluationBaseModel):
    datasetVersion: str = Field(
        pattern=r"^[0-9]+\.[0-9]+\.[0-9]+$"
    )

    name: str = Field(min_length=1)

    description: str = Field(min_length=1)

    split: Literal[
        "screening",
        "development",
        "held_out",
    ]

    cases: list[EvaluationCase]

    @model_validator(mode="after")
    def validate_unique_case_ids(self) -> Self:
        case_ids = [
            case.id for case in self.cases
        ]

        if len(case_ids) != len(set(case_ids)):
            raise ValueError(
                "Evaluation case IDs must be unique"
            )

        return self
