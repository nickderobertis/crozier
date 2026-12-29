

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .asset_order import AssetOrder


class SyncAlbumV1(UniversalBaseModel):
    created_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt", description="Created at")
    ]
    """
    Created at
    """

    description: str = pydantic.Field()
    """
    Album description
    """

    id: str = pydantic.Field()
    """
    Album ID
    """

    is_activity_enabled: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="isActivityEnabled"),
        pydantic.Field(alias="isActivityEnabled", description="Is activity enabled"),
    ]
    """
    Is activity enabled
    """

    name: str = pydantic.Field()
    """
    Album name
    """

    order: AssetOrder
    owner_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="ownerId"), pydantic.Field(alias="ownerId", description="Owner ID")
    ]
    """
    Owner ID
    """

    thumbnail_asset_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="thumbnailAssetId"),
        pydantic.Field(alias="thumbnailAssetId", description="Thumbnail asset ID"),
    ] = None
    """
    Thumbnail asset ID
    """

    updated_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt", description="Updated at")
    ]
    """
    Updated at
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
