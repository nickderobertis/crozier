

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .time_series_response_query_filters import TimeSeriesResponseQueryFilters
from .time_series_response_query_time_range import TimeSeriesResponseQueryTimeRange
from .time_series_response_query_time_unit import TimeSeriesResponseQueryTimeUnit


class TimeSeriesResponseQuery(UniversalBaseModel):
    dimension: typing.Optional[str] = pydantic.Field(default=None)
    """
    The dimension being queried
    """

    time_unit: typing_extensions.Annotated[
        typing.Optional[TimeSeriesResponseQueryTimeUnit],
        FieldMetadata(alias="timeUnit"),
        pydantic.Field(alias="timeUnit", description="The time unit used for grouping"),
    ] = None
    """
    The time unit used for grouping
    """

    time_range: typing_extensions.Annotated[
        typing.Optional[TimeSeriesResponseQueryTimeRange],
        FieldMetadata(alias="timeRange"),
        pydantic.Field(alias="timeRange"),
    ] = None
    filters: typing.Optional[TimeSeriesResponseQueryFilters] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
