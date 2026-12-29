

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .schedule_occurrences import ScheduleOccurrences
from .schedule_recurrence_kind import ScheduleRecurrenceKind


class ScheduleRecurrence(UniversalBaseModel):
    """
    Recurrence of one cron schedule. Kind `cron` uses `expression` and `timezone`; kind `every` uses `every_ms` and `anchor_at`.
    """

    anchor_at: typing.Optional[str] = pydantic.Field(default=None)
    """
    ISO 8601 instant that the interval counts from.
    """

    every_ms: typing.Optional[int] = pydantic.Field(default=None)
    """
    Interval in milliseconds.
    """

    expression: typing.Optional[str] = pydantic.Field(default=None)
    """
    Crontab expression with five fields, or six fields with leading seconds.
    """

    kind: ScheduleRecurrenceKind
    occurrences: typing.Optional[ScheduleOccurrences] = None
    timezone: typing.Optional[str] = pydantic.Field(default=None)
    """
    IANA timezone. A write can omit it and give the request `timezone` instead. A stored `cron` recurrence carries it.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
