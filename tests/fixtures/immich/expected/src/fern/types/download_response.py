

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DownloadResponse(UniversalBaseModel):
    archive_size: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="archiveSize"),
        pydantic.Field(alias="archiveSize", description="Maximum archive size in bytes"),
    ]
    """
    Maximum archive size in bytes
    """

    include_embedded_videos: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="includeEmbeddedVideos"),
        pydantic.Field(alias="includeEmbeddedVideos", description="Whether to include embedded videos in downloads"),
    ]
    """
    Whether to include embedded videos in downloads
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
