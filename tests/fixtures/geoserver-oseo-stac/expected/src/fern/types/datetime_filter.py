

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .datetime_interval import DatetimeInterval


class DatetimeFilter(UniversalBaseModel):
    """
    An object representing a date+time based filter.
    """

    datetime: typing.Optional[DatetimeInterval] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
