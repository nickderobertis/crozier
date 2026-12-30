

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .bdk_feature_snapshot_model import BdkFeatureSnapshotModel
from .bdk_metric_descriptor_model import BdkMetricDescriptorModel
from .metric_latency_model import MetricLatencyModel
from .metric_value_model import MetricValueModel


class MetricsSnapshotModel(UniversalBaseModel):
    meter: typing.Optional[str] = None
    features: typing.Optional[typing.Dict[str, typing.Optional[BdkFeatureSnapshotModel]]] = None
    available_metrics: typing_extensions.Annotated[
        typing.Optional[typing.List[BdkMetricDescriptorModel]],
        FieldMetadata(alias="availableMetrics"),
        pydantic.Field(alias="availableMetrics"),
    ] = None
    top_failures: typing_extensions.Annotated[
        typing.Optional[typing.List[MetricValueModel]],
        FieldMetadata(alias="topFailures"),
        pydantic.Field(alias="topFailures"),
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
    latency_highlights: typing_extensions.Annotated[
        typing.Optional[typing.List[MetricLatencyModel]],
        FieldMetadata(alias="latencyHighlights"),
        pydantic.Field(alias="latencyHighlights"),
    ] = None
    captured_at_utc: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="capturedAtUtc"), pydantic.Field(alias="capturedAtUtc")
    ] = None
    process_started_at_utc: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="processStartedAtUtc"),
        pydantic.Field(alias="processStartedAtUtc"),
    ] = None
    uptime_seconds: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="uptimeSeconds"), pydantic.Field(alias="uptimeSeconds")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
