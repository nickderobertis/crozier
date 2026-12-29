

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ScheduleOccurrences(UniversalBaseModel):
    """
    Bound of a recurring schedule: exactly one of `count` (due slots to run) or `until` (inclusive cutoff instant).
    """

    count: typing.Optional[int] = None
    until: typing.Optional[str] = pydantic.Field(default=None)
    """
    ISO 8601 instant, or a local time that the schedule timezone resolves. Stored as UTC.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
