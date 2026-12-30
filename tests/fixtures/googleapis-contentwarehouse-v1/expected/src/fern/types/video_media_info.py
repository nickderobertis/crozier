

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_audio_stream import VideoAudioStream
from .video_media_overview import VideoMediaOverview
from .video_video_stream import VideoVideoStream


class VideoMediaInfo(UniversalBaseModel):
    """
    Feel free to ignore this lint warning if only the trivia (e.g., comments) is is changed. LINT.IfChange
    """

    audio_stream: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoAudioStream]],
        FieldMetadata(alias="audioStream"),
        pydantic.Field(
            alias="audioStream", description="Each entry corresponds to one audio stream in the original media file."
        ),
    ] = None
    """
    Each entry corresponds to one audio stream in the original media file.
    """

    container_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="containerId"),
        pydantic.Field(
            alias="containerId",
            description="Container type of the file, e.g. FLV, H264, MP3. Uses the numeric value corresponding to the ContainerId enum objects, in order to avoid the dependency on vsi/videostreaminfo.proto. http://cs/symbol:ContainerId%20f:google3/video/vidproc/vsi/videostreaminfo.proto",
        ),
    ] = None
    """
    Container type of the file, e.g. FLV, H264, MP3. Uses the numeric value corresponding to the ContainerId enum objects, in order to avoid the dependency on vsi/videostreaminfo.proto. http://cs/symbol:ContainerId%20f:google3/video/vidproc/vsi/videostreaminfo.proto
    """

    file_size: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fileSize"),
        pydantic.Field(alias="fileSize", description="Media file size in bytes."),
    ] = None
    """
    Media file size in bytes.
    """

    overview: typing.Optional[VideoMediaOverview] = pydantic.Field(default=None)
    """
    This is a high-level description of the media. It does not contain PII.
    """

    video_stream: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoVideoStream]],
        FieldMetadata(alias="videoStream"),
        pydantic.Field(
            alias="videoStream",
            description="Each entry corresponds to one video stream (usually just one) in the original media file.",
        ),
    ] = None
    """
    Each entry corresponds to one video stream (usually just one) in the original media file.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
