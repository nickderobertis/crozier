

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_thumbnails_frame_file import VideoThumbnailsFrameFile


class VideoThumbnailsFrameFileList(UniversalBaseModel):
    """
    List of individual video frames, each saved as an image file
    """

    frame_files: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoThumbnailsFrameFile]],
        FieldMetadata(alias="frameFiles"),
        pydantic.Field(alias="frameFiles"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
