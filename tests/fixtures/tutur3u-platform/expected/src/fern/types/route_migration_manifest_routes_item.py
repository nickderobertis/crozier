

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .route_migration_manifest_routes_item_method import RouteMigrationManifestRoutesItemMethod
from .route_migration_manifest_routes_item_methods_item import RouteMigrationManifestRoutesItemMethodsItem
from .route_migration_manifest_routes_item_status import RouteMigrationManifestRoutesItemStatus
from .route_migration_manifest_routes_item_target_owner import RouteMigrationManifestRoutesItemTargetOwner


class RouteMigrationManifestRoutesItem(UniversalBaseModel):
    id: str
    kind: str
    method: typing.Optional[RouteMigrationManifestRoutesItemMethod] = None
    methods: typing.List[RouteMigrationManifestRoutesItemMethodsItem]
    parent_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="parentId"), pydantic.Field(alias="parentId")
    ] = None
    route_path: typing_extensions.Annotated[str, FieldMetadata(alias="routePath"), pydantic.Field(alias="routePath")]
    source_file: typing_extensions.Annotated[str, FieldMetadata(alias="sourceFile"), pydantic.Field(alias="sourceFile")]
    status: RouteMigrationManifestRoutesItemStatus
    target_owner: typing_extensions.Annotated[
        RouteMigrationManifestRoutesItemTargetOwner,
        FieldMetadata(alias="targetOwner"),
        pydantic.Field(alias="targetOwner"),
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
