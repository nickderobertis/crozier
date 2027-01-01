

from __future__ import annotations

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .asset_relationship_uid import AssetRelationshipUid
from .asset_uid import AssetUid
from .discovered_by_relationship_asset_scanner import DiscoveredByRelationshipAssetScanner
from .operation_user_uid import OperationUserUid


class SingleAssetRelationship_DiscoveredBy(UniversalBaseModel):
    relationship_type: typing_extensions.Annotated[
        typing.Literal["discoveredBy"],
        FieldMetadata(alias="relationshipType"),
        pydantic.Field(alias="relationshipType"),
    ] = "discoveredBy"
    asset_scanner: typing_extensions.Annotated[
        DiscoveredByRelationshipAssetScanner, FieldMetadata(alias="assetScanner"), pydantic.Field(alias="assetScanner")
    ]
    uid: typing.Optional[AssetRelationshipUid] = None
    source_asset_uid: typing_extensions.Annotated[
        AssetUid, FieldMetadata(alias="sourceAssetUid"), pydantic.Field(alias="sourceAssetUid")
    ]
    target_asset_uid: typing_extensions.Annotated[
        AssetUid, FieldMetadata(alias="targetAssetUid"), pydantic.Field(alias="targetAssetUid")
    ]
    starts_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="startsAt"), pydantic.Field(alias="startsAt")
    ]
    ends_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="endsAt"), pydantic.Field(alias="endsAt")
    ] = None
    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None
    updated_by: typing_extensions.Annotated[
        typing.Optional[OperationUserUid], FieldMetadata(alias="updatedBy"), pydantic.Field(alias="updatedBy")
    ] = None
    created_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None
    created_by: typing_extensions.Annotated[
        typing.Optional[OperationUserUid], FieldMetadata(alias="createdBy"), pydantic.Field(alias="createdBy")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


SingleAssetRelationship = SingleAssetRelationship_DiscoveredBy
