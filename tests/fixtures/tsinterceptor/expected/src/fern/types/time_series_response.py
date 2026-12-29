

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .time_series_response_data_item import TimeSeriesResponseDataItem
from .time_series_response_query import TimeSeriesResponseQuery


class TimeSeriesResponse(UniversalBaseModel):
    data: typing.Optional[typing.List[TimeSeriesResponseDataItem]] = None
    query: typing.Optional[TimeSeriesResponseQuery] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
