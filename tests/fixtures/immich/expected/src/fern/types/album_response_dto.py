

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .album_user_response_dto import AlbumUserResponseDto
from .asset_order import AssetOrder
from .contributor_count_response_dto import ContributorCountResponseDto


class AlbumResponseDto(UniversalBaseModel):
    album_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="albumName"), pydantic.Field(alias="albumName", description="Album name")
    ]
    """
    Album name
    """

    album_thumbnail_asset_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="albumThumbnailAssetId"),
        pydantic.Field(alias="albumThumbnailAssetId", description="Thumbnail asset ID"),
    ] = None
    """
    Thumbnail asset ID
    """

    album_users: typing_extensions.Annotated[
        typing.List[AlbumUserResponseDto],
        FieldMetadata(alias="albumUsers"),
        pydantic.Field(
            alias="albumUsers",
            description="First entry is always the album owner. Second entry is the auth user, if it differs from the owner. The rest are ordered alphabetically.",
        ),
    ]
    """
    First entry is always the album owner. Second entry is the auth user, if it differs from the owner. The rest are ordered alphabetically.
    """

    asset_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="assetCount"), pydantic.Field(alias="assetCount", description="Number of assets")
    ]
    """
    Number of assets
    """

    contributor_counts: typing_extensions.Annotated[
        typing.Optional[typing.List[ContributorCountResponseDto]],
        FieldMetadata(alias="contributorCounts"),
        pydantic.Field(alias="contributorCounts"),
    ] = None
    created_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt", description="Creation date")
    ]
    """
    Creation date
    """

    description: str = pydantic.Field()
    """
    Album description
    """

    end_date: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="endDate"),
        pydantic.Field(alias="endDate", description="UTC representation of (local) end date (latest asset)"),
    ] = None
    """
    UTC representation of (local) end date (latest asset)
    """

    has_shared_link: typing_extensions.Annotated[
        bool, FieldMetadata(alias="hasSharedLink"), pydantic.Field(alias="hasSharedLink", description="Has shared link")
    ]
    """
    Has shared link
    """

    id: str = pydantic.Field()
    """
    Album ID
    """

    is_activity_enabled: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="isActivityEnabled"),
        pydantic.Field(alias="isActivityEnabled", description="Activity feed enabled"),
    ]
    """
    Activity feed enabled
    """

    last_modified_asset_timestamp: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastModifiedAssetTimestamp"),
        pydantic.Field(alias="lastModifiedAssetTimestamp", description="Last modified asset timestamp"),
    ] = None
    """
    Last modified asset timestamp
    """

    order: typing.Optional[AssetOrder] = None
    shared: bool = pydantic.Field()
    """
    Is shared album
    """

    start_date: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="startDate"),
        pydantic.Field(alias="startDate", description="UTC representation of (local) start date (earliest asset)"),
    ] = None
    """
    UTC representation of (local) start date (earliest asset)
    """

    updated_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt", description="Last update date")
    ]
    """
    Last update date
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
