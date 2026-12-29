

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class UsageByUserDto(UniversalBaseModel):
    photos: int = pydantic.Field()
    """
    Number of photos
    """

    quota_size_in_bytes: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="quotaSizeInBytes"),
        pydantic.Field(alias="quotaSizeInBytes", description="User quota size in bytes (null if unlimited)"),
    ] = None
    """
    User quota size in bytes (null if unlimited)
    """

    usage: int = pydantic.Field()
    """
    Total storage usage in bytes
    """

    usage_photos: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="usagePhotos"),
        pydantic.Field(alias="usagePhotos", description="Storage usage for photos in bytes"),
    ]
    """
    Storage usage for photos in bytes
    """

    usage_videos: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="usageVideos"),
        pydantic.Field(alias="usageVideos", description="Storage usage for videos in bytes"),
    ]
    """
    Storage usage for videos in bytes
    """

    user_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="userId"), pydantic.Field(alias="userId", description="User ID")
    ]
    """
    User ID
    """

    user_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="userName"), pydantic.Field(alias="userName", description="User name")
    ]
    """
    User name
    """

    videos: int = pydantic.Field()
    """
    Number of videos
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
