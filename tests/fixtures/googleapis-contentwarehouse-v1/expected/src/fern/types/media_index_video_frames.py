

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .media_index_video_frame import MediaIndexVideoFrame


class MediaIndexVideoFrames(UniversalBaseModel):
    """
    Data about multiple video frames associated with the video.
    """

    video_frames: typing_extensions.Annotated[
        typing.Optional[typing.List[MediaIndexVideoFrame]],
        FieldMetadata(alias="videoFrames"),
        pydantic.Field(alias="videoFrames"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
