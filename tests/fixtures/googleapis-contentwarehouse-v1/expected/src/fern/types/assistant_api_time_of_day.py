

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AssistantApiTimeOfDay(UniversalBaseModel):
    """
    A civil time relative to a timezone.
    """

    hour: typing.Optional[int] = pydantic.Field(default=None)
    """
    The hour, in 0...23.
    """

    minute: typing.Optional[int] = pydantic.Field(default=None)
    """
    The minute, in 0...59.
    """

    nanosecond: typing.Optional[int] = pydantic.Field(default=None)
    """
    The fraction of seconds in nanoseconds, in 0..999999999.
    """

    second: typing.Optional[int] = pydantic.Field(default=None)
    """
    The second, in 0...59. Leap seconds are not supported.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
