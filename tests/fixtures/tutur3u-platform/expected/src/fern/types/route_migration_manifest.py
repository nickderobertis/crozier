

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .route_manifest_progress import RouteManifestProgress
from .route_manifest_summary import RouteManifestSummary
from .route_migration_manifest_routes_item import RouteMigrationManifestRoutesItem


class RouteMigrationManifest(UniversalBaseModel):
    generated_by: typing_extensions.Annotated[
        str, FieldMetadata(alias="generatedBy"), pydantic.Field(alias="generatedBy")
    ]
    progress: RouteManifestProgress
    routes: typing.List[RouteMigrationManifestRoutesItem]
    summary: RouteManifestSummary

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
