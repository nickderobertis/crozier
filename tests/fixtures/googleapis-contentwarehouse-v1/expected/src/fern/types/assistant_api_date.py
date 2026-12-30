

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AssistantApiDate(UniversalBaseModel):
    """
    A Gregorian calendar date.
    """

    day: typing.Optional[int] = pydantic.Field(default=None)
    """
    The day, in 1...31.
    """

    month: typing.Optional[int] = pydantic.Field(default=None)
    """
    The month, in 1...12.
    """

    year: typing.Optional[int] = pydantic.Field(default=None)
    """
    The year, e.g. 2016.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
