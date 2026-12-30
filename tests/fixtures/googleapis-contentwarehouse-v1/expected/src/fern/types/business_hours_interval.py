

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class BusinessHoursInterval(UniversalBaseModel):
    end: typing.Optional[int] = pydantic.Field(default=None)
    """
    The interval ends at the start of this second
    """

    start: typing.Optional[int] = pydantic.Field(default=None)
    """
    Time in seconds since Midnight-Monday-Morn
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
