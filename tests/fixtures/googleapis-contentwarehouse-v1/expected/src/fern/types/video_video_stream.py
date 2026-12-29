

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoVideoStream(UniversalBaseModel):
    bitrate: typing.Optional[str] = pydantic.Field(default=None)
    """
    Video bitrate in bits/s.
    """

    codec_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="codecId"),
        pydantic.Field(
            alias="codecId",
            description="Video codec ID. Uses the numeric value corresponding to the CodecId enum object, in order to avoid the dependency on vsi/videostreaminfo.proto. http://cs/symbol:CodecId%20f:google3/video/vidproc/vsi/videostreaminfo.proto",
        ),
    ] = None
    """
    Video codec ID. Uses the numeric value corresponding to the CodecId enum object, in order to avoid the dependency on vsi/videostreaminfo.proto. http://cs/symbol:CodecId%20f:google3/video/vidproc/vsi/videostreaminfo.proto
    """

    fps: typing.Optional[float] = pydantic.Field(default=None)
    """
    Video frame per second, obtained by parsing video header information. The value can be inaccurate for some types of codecs. See comments at http://cs/symbol:video_fps%20f:google3/video/vidproc/vsi/videostreaminfo.proto
    """

    height: typing.Optional[int] = None
    length_sec: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="lengthSec"),
        pydantic.Field(
            alias="lengthSec",
            description="Video length, in seconds. This value is derived from metadata in the source video, and often differs from the actual duration of any given transcode. In videos without valid timestamps, this value is not calculable, and is reported as zero.",
        ),
    ] = None
    """
    Video length, in seconds. This value is derived from metadata in the source video, and often differs from the actual duration of any given transcode. In videos without valid timestamps, this value is not calculable, and is reported as zero.
    """

    stream_index: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="streamIndex"),
        pydantic.Field(alias="streamIndex", description="Index of the stream in the file, 0-based."),
    ] = None
    """
    Index of the stream in the file, 0-based.
    """

    width: typing.Optional[int] = pydantic.Field(default=None)
    """
    The video stream's width and height. Important notes: 1) These are the coded dimensions of the video stream and DO NOT take into account any rotation metadata that may be present in the video container. Prefer to use the MediaOverview::resolution and MediaOverview::orientation when possible. 2) In the case you want detailed displayed width/height information, you can use the MediaOverview::orientation to determine the displayed dimensions. E.g., in the case of PORTRAIT orientation: displayed_width = min(width, height) displayed_height = max(width, height) And for LANDSCAPE orientation: displayed_width = max(width, height) displayed_height = min(width, height)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
