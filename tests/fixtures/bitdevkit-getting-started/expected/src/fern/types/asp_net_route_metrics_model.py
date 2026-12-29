

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AspNetRouteMetricsModel(UniversalBaseModel):
    method: typing.Optional[str] = None
    route: typing.Optional[str] = None
    request_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="requestCount"), pydantic.Field(alias="requestCount")
    ] = None
    status1xx: typing.Optional[int] = None
    status2xx: typing.Optional[int] = None
    status3xx: typing.Optional[int] = None
    status4xx: typing.Optional[int] = None
    status5xx: typing.Optional[int] = None
    failure_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="failureCount"), pydantic.Field(alias="failureCount")
    ] = None
    failure_rate_percent: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="failureRatePercent"), pydantic.Field(alias="failureRatePercent")
    ] = None
    total_latency_ms: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="totalLatencyMs"), pydantic.Field(alias="totalLatencyMs")
    ] = None
    average_latency_ms: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="averageLatencyMs"), pydantic.Field(alias="averageLatencyMs")
    ] = None
    last_request_at_utc: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="lastRequestAtUtc"), pydantic.Field(alias="lastRequestAtUtc")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
