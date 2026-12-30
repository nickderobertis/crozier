

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .usage_by_user_dto import UsageByUserDto


class ServerStatsResponseDto(UniversalBaseModel):
    photos: int = pydantic.Field()
    """
    Total number of photos
    """

    usage: int = pydantic.Field()
    """
    Total storage usage in bytes
    """

    usage_by_user: typing_extensions.Annotated[
        typing.List[UsageByUserDto],
        FieldMetadata(alias="usageByUser"),
        pydantic.Field(alias="usageByUser", description="Array of usage for each user"),
    ]
    """
    Array of usage for each user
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

    videos: int = pydantic.Field()
    """
    Total number of videos
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
