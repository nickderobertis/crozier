

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .asset_type_enum import AssetTypeEnum
from .asset_visibility import AssetVisibility


class SyncAssetV1(UniversalBaseModel):
    checksum: str = pydantic.Field()
    """
    Checksum
    """

    created_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt", description="Uploaded to Immich at"),
    ] = None
    """
    Uploaded to Immich at
    """

    deleted_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="deletedAt"),
        pydantic.Field(alias="deletedAt", description="Deleted at"),
    ] = None
    """
    Deleted at
    """

    duration: typing.Optional[str] = pydantic.Field(default=None)
    """
    Duration
    """

    file_created_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="fileCreatedAt"),
        pydantic.Field(alias="fileCreatedAt", description="File created at"),
    ] = None
    """
    File created at
    """

    file_modified_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="fileModifiedAt"),
        pydantic.Field(alias="fileModifiedAt", description="File modified at"),
    ] = None
    """
    File modified at
    """

    height: typing.Optional[int] = pydantic.Field(default=None)
    """
    Asset height
    """

    id: str = pydantic.Field()
    """
    Asset ID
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
        typing.Optional[dt.datetime],
        FieldMetadata(alias="localDateTime"),
        pydantic.Field(alias="localDateTime", description="Local date time"),
    ] = None
    """
    Local date time
    """

    original_file_name: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="originalFileName"),
        pydantic.Field(alias="originalFileName", description="Original file name"),
    ]
    """
    Original file name
    """

    owner_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="ownerId"), pydantic.Field(alias="ownerId", description="Owner ID")
    ]
    """
    Owner ID
    """

    stack_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="stackId"), pydantic.Field(alias="stackId", description="Stack ID")
    ] = None
    """
    Stack ID
    """

    thumbhash: typing.Optional[str] = pydantic.Field(default=None)
    """
    Thumbhash
    """

    type: AssetTypeEnum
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
