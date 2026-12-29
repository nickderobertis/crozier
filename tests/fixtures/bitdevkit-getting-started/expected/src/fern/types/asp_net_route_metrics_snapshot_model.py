

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .asp_net_route_metrics_model import AspNetRouteMetricsModel


class AspNetRouteMetricsSnapshotModel(UniversalBaseModel):
    tracked_route_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="trackedRouteCount"), pydantic.Field(alias="trackedRouteCount")
    ] = None
    routes: typing.Optional[typing.List[AspNetRouteMetricsModel]] = None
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
