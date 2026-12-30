

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .metric_latency_model import MetricLatencyModel
from .metric_value_model import MetricValueModel


class MetricsOverviewFeatureModel(UniversalBaseModel):
    name: typing.Optional[str] = None
    success_total: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="successTotal"), pydantic.Field(alias="successTotal")
    ] = None
    failure_total: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="failureTotal"), pydantic.Field(alias="failureTotal")
    ] = None
    current_total: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="currentTotal"), pydantic.Field(alias="currentTotal")
    ] = None
    top_throughput: typing_extensions.Annotated[
        typing.Optional[MetricValueModel], FieldMetadata(alias="topThroughput"), pydantic.Field(alias="topThroughput")
    ] = None
    top_current: typing_extensions.Annotated[
        typing.Optional[MetricValueModel], FieldMetadata(alias="topCurrent"), pydantic.Field(alias="topCurrent")
    ] = None
    slowest_series: typing_extensions.Annotated[
        typing.Optional[MetricLatencyModel], FieldMetadata(alias="slowestSeries"), pydantic.Field(alias="slowestSeries")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
