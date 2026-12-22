from datetime import datetime, date
from typing import Self

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    field_validator,
    model_validator
)

from .enums import DeadlineConfidence


class Deadline(BaseModel):
    model_config = ConfigDict(
        strict=True,
        extra="forbid"
    )

    dueAt: datetime | None = None
    confidence: DeadlineConfidence
    verbatimText: str | None = None

    @model_validator(mode="after")
    def validate_deadline(self) -> Self:

        if self.confidence == DeadlineConfidence.NONE:
            if self.dueAt is not None or self.verbatimText is not None:
                raise ValueError(
                    "NONE confidence cannot contain deadline information"
                )

        else:
            if not self.verbatimText or not self.verbatimText.strip():
                raise ValueError(
                    "Deadline requires supporting text"
                )

        if self.dueAt is not None:
            if self.dueAt.utcoffset() is None:
                raise ValueError(
                    "Deadline timestamp must include timezone"
                )

        return self


class EmailEvent(BaseModel):
    model_config = ConfigDict(
        strict=True,
        extra="forbid"
    )

    title: str = Field(min_length=1)
    start: datetime | date | None = None
    end: datetime | date | None = None
    location: str | None = None
    isAllDay: bool

    @field_validator("title")
    @classmethod
    def validate_title(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Event title cannot be blank")

        return value.strip()

    @model_validator(mode="after")
    def validate_event(self) -> Self:

        for value in (self.start, self.end):

            if isinstance(value, datetime):

                if self.isAllDay:
                    raise ValueError(
                        "All-day events must use dates, not timestamps"
                    )

                if value.utcoffset() is None:
                    raise ValueError(
                        "Event timestamp must include timezone"
                    )

        if self.end is not None and self.start is None:
            raise ValueError(
                "Event end requires a start"
            )

        if self.start is not None and self.end is not None:

            if type(self.start) is not type(self.end):
                raise ValueError(
                    "Event start and end must use matching date types"
                )

            if self.end < self.start:
                raise ValueError(
                    "Event cannot end before it starts"
                )

        return self


class ActionItem(BaseModel):
    model_config = ConfigDict(
        strict=True,
        extra="forbid"
    )

    text: str = Field(min_length=1)
    assignee: str | None = None
    dueDate: datetime | date | None = None

    @field_validator("text")
    @classmethod
    def validate_text(cls, value: str) -> str:

        if not value.strip():
            raise ValueError(
                "Action item cannot be blank"
            )

        return value.strip()

    @field_validator("dueDate")
    @classmethod
    def validate_due_date(cls, value):

        if isinstance(value, datetime):
            if value.utcoffset() is None:
                raise ValueError(
                    "Action deadline must include timezone"
                )

        return value