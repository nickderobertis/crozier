

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_clip_info import VideoClipInfo
from .video_video_stream_info_timed_text_stream_codec_id import VideoVideoStreamInfoTimedTextStreamCodecId


class VideoVideoStreamInfoTimedTextStream(UniversalBaseModel):
    """
    Timed text streams refer to the streams that are separated from audio and video streams. Closed caption streams embedded in video streams (e.g. MPEG-2 - Line 21) do not belong here.
    """

    codec_id: typing_extensions.Annotated[
        typing.Optional[VideoVideoStreamInfoTimedTextStreamCodecId],
        FieldMetadata(alias="codecId"),
        pydantic.Field(alias="codecId", description="Codec information."),
    ] = None
    """
    Codec information.
    """

    metadata: typing.Optional[typing.List[VideoClipInfo]] = pydantic.Field(default=None)
    """
    Metadata for the stream.
    """

    stream_codec_tag: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="streamCodecTag"), pydantic.Field(alias="streamCodecTag")
    ] = None
    stream_index: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="streamIndex"),
        pydantic.Field(alias="streamIndex", description="Index of the stream in the file. it is 0 based."),
    ] = None
    """
    Index of the stream in the file. it is 0 based.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
