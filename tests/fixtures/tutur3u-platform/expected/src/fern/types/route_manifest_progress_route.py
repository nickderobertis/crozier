

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .route_manifest_progress_route_method import RouteManifestProgressRouteMethod
from .route_manifest_progress_route_methods_item import RouteManifestProgressRouteMethodsItem
from .route_manifest_progress_route_status import RouteManifestProgressRouteStatus
from .route_manifest_progress_route_target_owner import RouteManifestProgressRouteTargetOwner


class RouteManifestProgressRoute(UniversalBaseModel):
    id: typing.Optional[str] = None
    kind: str
    method: typing.Optional[RouteManifestProgressRouteMethod] = None
    methods: typing.List[RouteManifestProgressRouteMethodsItem]
    parent_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="parentId"), pydantic.Field(alias="parentId")
    ] = None
    route_path: typing_extensions.Annotated[str, FieldMetadata(alias="routePath"), pydantic.Field(alias="routePath")]
    source_file: typing_extensions.Annotated[str, FieldMetadata(alias="sourceFile"), pydantic.Field(alias="sourceFile")]
    status: RouteManifestProgressRouteStatus
    target_owner: typing_extensions.Annotated[
        RouteManifestProgressRouteTargetOwner, FieldMetadata(alias="targetOwner"), pydantic.Field(alias="targetOwner")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
