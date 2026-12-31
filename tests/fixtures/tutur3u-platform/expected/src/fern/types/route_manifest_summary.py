

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .route_manifest_summary_method_counts import RouteManifestSummaryMethodCounts


class RouteManifestSummary(UniversalBaseModel):
    api_routes: typing_extensions.Annotated[int, FieldMetadata(alias="apiRoutes"), pydantic.Field(alias="apiRoutes")]
    cron_routes: typing_extensions.Annotated[int, FieldMetadata(alias="cronRoutes"), pydantic.Field(alias="cronRoutes")]
    layouts: int
    method_counts: typing_extensions.Annotated[
        RouteManifestSummaryMethodCounts, FieldMetadata(alias="methodCounts"), pydantic.Field(alias="methodCounts")
    ]
    pages: int
    route_handlers: typing_extensions.Annotated[
        int, FieldMetadata(alias="routeHandlers"), pydantic.Field(alias="routeHandlers")
    ]
    total: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
