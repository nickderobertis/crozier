

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .bdk_histogram_snapshot_model import BdkHistogramSnapshotModel
from .metric_latency_model import MetricLatencyModel
from .metric_value_model import MetricValueModel


class BdkFeatureSnapshotModel(UniversalBaseModel):
    name: typing.Optional[str] = None
    counters: typing.Optional[typing.Dict[str, typing.Optional[float]]] = None
    current: typing.Optional[typing.Dict[str, typing.Optional[float]]] = None
    durations: typing.Optional[typing.Dict[str, typing.Optional[BdkHistogramSnapshotModel]]] = None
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
        typing.Optional[typing.List[MetricValueModel]],
        FieldMetadata(alias="topThroughput"),
        pydantic.Field(alias="topThroughput"),
    ] = None
    top_current: typing_extensions.Annotated[
        typing.Optional[typing.List[MetricValueModel]],
        FieldMetadata(alias="topCurrent"),
        pydantic.Field(alias="topCurrent"),
    ] = None
    top_failures: typing_extensions.Annotated[
        typing.Optional[typing.List[MetricValueModel]],
        FieldMetadata(alias="topFailures"),
        pydantic.Field(alias="topFailures"),
    ] = None
    latency_highlights: typing_extensions.Annotated[
        typing.Optional[typing.List[MetricLatencyModel]],
        FieldMetadata(alias="latencyHighlights"),
        pydantic.Field(alias="latencyHighlights"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
