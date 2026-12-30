

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AspNetMetricsSnapshotModel(UniversalBaseModel):
    total_requests: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="totalRequests"), pydantic.Field(alias="totalRequests")
    ] = None
    tracked_route_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="trackedRouteCount"), pydantic.Field(alias="trackedRouteCount")
    ] = None
    active_requests: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="activeRequests"), pydantic.Field(alias="activeRequests")
    ] = None
    max_observed_concurrent_requests: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxObservedConcurrentRequests"),
        pydantic.Field(alias="maxObservedConcurrentRequests"),
    ] = None
    failed_requests: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="failedRequests"), pydantic.Field(alias="failedRequests")
    ] = None
    failure_rate_percent: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="failureRatePercent"), pydantic.Field(alias="failureRatePercent")
    ] = None
    average_latency_ms: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="averageLatencyMs"), pydantic.Field(alias="averageLatencyMs")
    ] = None
    total_latency_ms: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="totalLatencyMs"), pydantic.Field(alias="totalLatencyMs")
    ] = None
    requests_per_minute: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="requestsPerMinute"), pydantic.Field(alias="requestsPerMinute")
    ] = None
    status1xx: typing.Optional[int] = None
    status2xx: typing.Optional[int] = None
    status3xx: typing.Optional[int] = None
    status4xx: typing.Optional[int] = None
    status5xx: typing.Optional[int] = None
    last_request_at_utc: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="lastRequestAtUtc"), pydantic.Field(alias="lastRequestAtUtc")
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
