

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LocalTime(UniversalBaseModel):
    """
    Represents a time part of a given date
    """

    hour: typing.Optional[int] = pydantic.Field(default=None)
    """
    An hour of the day. Available values: 0-23
    """

    minute: typing.Optional[int] = pydantic.Field(default=None)
    """
    The minutes. Available values: 0-59
    """

    nano: typing.Optional[int] = pydantic.Field(default=None)
    """
    ~
    """

    second: typing.Optional[int] = pydantic.Field(default=None)
    """
    The seconds.  Available values: 0-59
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
