

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .asset_visibility import AssetVisibility


class TimeBucketAssetResponseDto(UniversalBaseModel):
    city: typing.Optional[typing.List[typing.Optional[str]]] = pydantic.Field(default=None)
    """
    Array of city names extracted from EXIF GPS data
    """

    country: typing.Optional[typing.List[typing.Optional[str]]] = pydantic.Field(default=None)
    """
    Array of country names extracted from EXIF GPS data
    """

    created_at: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="createdAt"),
        pydantic.Field(
            alias="createdAt", description="Array of UTC timestamps when each asset was originally uploaded to Immich"
        ),
    ]
    """
    Array of UTC timestamps when each asset was originally uploaded to Immich
    """

    duration: typing.List[typing.Optional[int]] = pydantic.Field()
    """
    Array of video/gif durations in milliseconds (null for static images)
    """

    file_created_at: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="fileCreatedAt"),
        pydantic.Field(alias="fileCreatedAt", description="Array of file creation timestamps in UTC"),
    ]
    """
    Array of file creation timestamps in UTC
    """

    id: typing.List[str] = pydantic.Field()
    """
    Array of asset IDs in the time bucket
    """

    is_favorite: typing_extensions.Annotated[
        typing.List[bool],
        FieldMetadata(alias="isFavorite"),
        pydantic.Field(alias="isFavorite", description="Array indicating whether each asset is favorited"),
    ]
    """
    Array indicating whether each asset is favorited
    """

    is_image: typing_extensions.Annotated[
        typing.List[bool],
        FieldMetadata(alias="isImage"),
        pydantic.Field(
            alias="isImage", description="Array indicating whether each asset is an image (false for videos)"
        ),
    ]
    """
    Array indicating whether each asset is an image (false for videos)
    """

    is_trashed: typing_extensions.Annotated[
        typing.List[bool],
        FieldMetadata(alias="isTrashed"),
        pydantic.Field(alias="isTrashed", description="Array indicating whether each asset is in the trash"),
    ]
    """
    Array indicating whether each asset is in the trash
    """

    latitude: typing.Optional[typing.List[typing.Optional[float]]] = pydantic.Field(default=None)
    """
    Array of latitude coordinates extracted from EXIF GPS data
    """

    live_photo_video_id: typing_extensions.Annotated[
        typing.List[typing.Optional[str]],
        FieldMetadata(alias="livePhotoVideoId"),
        pydantic.Field(
            alias="livePhotoVideoId", description="Array of live photo video asset IDs (null for non-live photos)"
        ),
    ]
    """
    Array of live photo video asset IDs (null for non-live photos)
    """

    local_offset_hours: typing_extensions.Annotated[
        typing.List[float],
        FieldMetadata(alias="localOffsetHours"),
        pydantic.Field(
            alias="localOffsetHours",
            description="Array of UTC offset hours at the time each photo was taken. Positive values are east of UTC, negative values are west of UTC. Values may be fractional (e.g., 5.5 for +05:30, -9.75 for -09:45). Applying this offset to 'fileCreatedAt' will give you the time the photo was taken from the photographer's perspective.",
        ),
    ]
    """
    Array of UTC offset hours at the time each photo was taken. Positive values are east of UTC, negative values are west of UTC. Values may be fractional (e.g., 5.5 for +05:30, -9.75 for -09:45). Applying this offset to 'fileCreatedAt' will give you the time the photo was taken from the photographer's perspective.
    """

    longitude: typing.Optional[typing.List[typing.Optional[float]]] = pydantic.Field(default=None)
    """
    Array of longitude coordinates extracted from EXIF GPS data
    """

    owner_id: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="ownerId"),
        pydantic.Field(alias="ownerId", description="Array of owner IDs for each asset"),
    ]
    """
    Array of owner IDs for each asset
    """

    projection_type: typing_extensions.Annotated[
        typing.List[typing.Optional[str]],
        FieldMetadata(alias="projectionType"),
        pydantic.Field(
            alias="projectionType",
            description='Array of projection types for 360° content (e.g., "EQUIRECTANGULAR", "CUBEFACE", "CYLINDRICAL")',
        ),
    ]
    """
    Array of projection types for 360° content (e.g., "EQUIRECTANGULAR", "CUBEFACE", "CYLINDRICAL")
    """

    ratio: typing.List[float] = pydantic.Field()
    """
    Array of aspect ratios (width/height) for each asset
    """

    stack: typing.Optional[typing.List[typing.Optional[typing.List[str]]]] = pydantic.Field(default=None)
    """
    Array of stack information as [stackId, assetCount] tuples (null for non-stacked assets)
    """

    thumbhash: typing.List[typing.Optional[str]] = pydantic.Field()
    """
    Array of BlurHash strings for generating asset previews (base64 encoded)
    """

    visibility: typing.List[AssetVisibility] = pydantic.Field()
    """
    Array of visibility statuses for each asset (e.g., ARCHIVE, TIMELINE, HIDDEN, LOCKED)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
