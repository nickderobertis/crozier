

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class TimeSeriesResponseQueryTimeRange(UniversalBaseModel):
    start: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Start of the time range
    """

    end: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    End of the time range
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
