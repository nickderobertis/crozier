

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .route_manifest_progress_bucket import RouteManifestProgressBucket
from .route_manifest_progress_route import RouteManifestProgressRoute


class RouteManifestProgress(UniversalBaseModel):
    by_kind: typing_extensions.Annotated[
        typing.List[RouteManifestProgressBucket], FieldMetadata(alias="byKind"), pydantic.Field(alias="byKind")
    ]
    by_owner: typing_extensions.Annotated[
        typing.List[RouteManifestProgressBucket], FieldMetadata(alias="byOwner"), pydantic.Field(alias="byOwner")
    ]
    top_legacy_routes: typing_extensions.Annotated[
        typing.List[RouteManifestProgressRoute],
        FieldMetadata(alias="topLegacyRoutes"),
        pydantic.Field(alias="topLegacyRoutes"),
    ]
    totals: RouteManifestProgressBucket

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
