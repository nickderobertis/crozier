

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .asset_stack_response_dto import AssetStackResponseDto
from .asset_type_enum import AssetTypeEnum
from .asset_visibility import AssetVisibility
from .exif_response_dto import ExifResponseDto
from .person_response_dto import PersonResponseDto
from .tag_response_dto import TagResponseDto
from .user_response_dto import UserResponseDto


class AssetResponseDto(UniversalBaseModel):
    checksum: str = pydantic.Field()
    """
    Base64 encoded SHA1 hash
    """

    created_at: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="createdAt"),
        pydantic.Field(
            alias="createdAt", description="The UTC timestamp when the asset was originally uploaded to Immich."
        ),
    ]
    """
    The UTC timestamp when the asset was originally uploaded to Immich.
    """

    duplicate_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="duplicateId"),
        pydantic.Field(alias="duplicateId", description="Duplicate group ID"),
    ] = None
    """
    Duplicate group ID
    """

    duration: typing.Optional[int] = pydantic.Field(default=None)
    """
    Video/gif duration in milliseconds (null for static images)
    """

    exif_info: typing_extensions.Annotated[
        typing.Optional[ExifResponseDto], FieldMetadata(alias="exifInfo"), pydantic.Field(alias="exifInfo")
    ] = None
    file_created_at: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="fileCreatedAt"),
        pydantic.Field(
            alias="fileCreatedAt",
            description="The actual UTC timestamp when the file was created/captured, preserving timezone information. This is the authoritative timestamp for chronological sorting within timeline groups. Combined with timezone data, this can be used to determine the exact moment the photo was taken.",
        ),
    ]
    """
    The actual UTC timestamp when the file was created/captured, preserving timezone information. This is the authoritative timestamp for chronological sorting within timeline groups. Combined with timezone data, this can be used to determine the exact moment the photo was taken.
    """

    file_modified_at: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="fileModifiedAt"),
        pydantic.Field(
            alias="fileModifiedAt",
            description="The UTC timestamp when the file was last modified on the filesystem. This reflects the last time the physical file was changed, which may be different from when the photo was originally taken.",
        ),
    ]
    """
    The UTC timestamp when the file was last modified on the filesystem. This reflects the last time the physical file was changed, which may be different from when the photo was originally taken.
    """

    has_metadata: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="hasMetadata"),
        pydantic.Field(alias="hasMetadata", description="Whether asset has metadata"),
    ]
    """
    Whether asset has metadata
    """

    height: typing.Optional[int] = pydantic.Field(default=None)
    """
    Asset height
    """

    id: str = pydantic.Field()
    """
    Asset ID
    """

    is_archived: typing_extensions.Annotated[
        bool, FieldMetadata(alias="isArchived"), pydantic.Field(alias="isArchived", description="Is archived")
    ]
    """
    Is archived
    """

    is_edited: typing_extensions.Annotated[
        bool, FieldMetadata(alias="isEdited"), pydantic.Field(alias="isEdited", description="Is edited")
    ]
    """
    Is edited
    """

    is_favorite: typing_extensions.Annotated[
        bool, FieldMetadata(alias="isFavorite"), pydantic.Field(alias="isFavorite", description="Is favorite")
    ]
    """
    Is favorite
    """

    is_offline: typing_extensions.Annotated[
        bool, FieldMetadata(alias="isOffline"), pydantic.Field(alias="isOffline", description="Is offline")
    ]
    """
    Is offline
    """

    is_trashed: typing_extensions.Annotated[
        bool, FieldMetadata(alias="isTrashed"), pydantic.Field(alias="isTrashed", description="Is trashed")
    ]
    """
    Is trashed
    """

    library_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="libraryId"),
        pydantic.Field(alias="libraryId", description="Library ID"),
    ] = None
    """
    Library ID
    """

    live_photo_video_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="livePhotoVideoId"),
        pydantic.Field(alias="livePhotoVideoId", description="Live photo video ID"),
    ] = None
    """
    Live photo video ID
    """

    local_date_time: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="localDateTime"),
        pydantic.Field(
            alias="localDateTime",
            description='The local date and time when the photo/video was taken, derived from EXIF metadata. This represents the photographer\'s local time regardless of timezone, stored as a timezone-agnostic timestamp. Used for timeline grouping by "local" days and months.',
        ),
    ]
    """
    The local date and time when the photo/video was taken, derived from EXIF metadata. This represents the photographer's local time regardless of timezone, stored as a timezone-agnostic timestamp. Used for timeline grouping by "local" days and months.
    """

    original_file_name: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="originalFileName"),
        pydantic.Field(alias="originalFileName", description="Original file name"),
    ]
    """
    Original file name
    """

    original_mime_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="originalMimeType"),
        pydantic.Field(alias="originalMimeType", description="Original MIME type"),
    ] = None
    """
    Original MIME type
    """

    original_path: typing_extensions.Annotated[
        str, FieldMetadata(alias="originalPath"), pydantic.Field(alias="originalPath", description="Original file path")
    ]
    """
    Original file path
    """

    owner: typing.Optional[UserResponseDto] = None
    owner_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="ownerId"), pydantic.Field(alias="ownerId", description="Owner user ID")
    ]
    """
    Owner user ID
    """

    people: typing.Optional[typing.List[PersonResponseDto]] = None
    resized: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Is resized
    """

    stack: typing.Optional[AssetStackResponseDto] = None
    tags: typing.Optional[typing.List[TagResponseDto]] = None
    thumbhash: typing.Optional[str] = pydantic.Field(default=None)
    """
    Thumbhash for thumbnail generation (base64) also used as the c query param for thumbnail cache busting.
    """

    type: AssetTypeEnum
    updated_at: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="updatedAt"),
        pydantic.Field(
            alias="updatedAt",
            description="The UTC timestamp when the asset record was last updated in the database. This is automatically maintained by the database and reflects when any field in the asset was last modified.",
        ),
    ]
    """
    The UTC timestamp when the asset record was last updated in the database. This is automatically maintained by the database and reflects when any field in the asset was last modified.
    """

    visibility: AssetVisibility
    width: typing.Optional[int] = pydantic.Field(default=None)
    """
    Asset width
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
