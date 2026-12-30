

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_ambisonics_ambisonics_metadata import VideoAmbisonicsAmbisonicsMetadata
from .video_clip_info import VideoClipInfo
from .video_video_stream_info_audio_stream_channel_position_item import (
    VideoVideoStreamInfoAudioStreamChannelPositionItem,
)
from .video_video_stream_info_audio_stream_codec_id import VideoVideoStreamInfoAudioStreamCodecId
from .video_video_stream_info_audio_stream_profile import VideoVideoStreamInfoAudioStreamProfile


class VideoVideoStreamInfoAudioStream(UniversalBaseModel):
    """
    Next id: 25
    """

    ambisonics: typing.Optional[VideoAmbisonicsAmbisonicsMetadata] = pydantic.Field(default=None)
    """
    Optional ambisonics metadata.
    """

    bitrate: typing.Optional[str] = pydantic.Field(default=None)
    """
    audio bitrate in bits/s
    """

    channel_position: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoVideoStreamInfoAudioStreamChannelPositionItem]],
        FieldMetadata(alias="channelPosition"),
        pydantic.Field(alias="channelPosition"),
    ] = None
    channels: typing.Optional[int] = pydantic.Field(default=None)
    """
    number of audio channels
    """

    clock_discontinuity_us: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="clockDiscontinuityUs"),
        pydantic.Field(
            alias="clockDiscontinuityUs",
            description="some container allows for a clock discontinuity. In this case, the end_timestamp may not be the correct DTS of the stream.",
        ),
    ] = None
    """
    some container allows for a clock discontinuity. In this case, the end_timestamp may not be the correct DTS of the stream.
    """

    codec_fourcc: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="codecFourcc"), pydantic.Field(alias="codecFourcc")
    ] = None
    codec_id: typing_extensions.Annotated[
        typing.Optional[VideoVideoStreamInfoAudioStreamCodecId],
        FieldMetadata(alias="codecId"),
        pydantic.Field(alias="codecId", description="Primary audio codec information"),
    ] = None
    """
    Primary audio codec information
    """

    codec_string: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="codecString"),
        pydantic.Field(alias="codecString", description="RFC6381 Codec string."),
    ] = None
    """
    RFC6381 Codec string.
    """

    content_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="contentType"),
        pydantic.Field(
            alias="contentType", description="Specifies the content_type of the audio stream as given in the metadata."
        ),
    ] = None
    """
    Specifies the content_type of the audio stream as given in the metadata.
    """

    decode_offset: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="decodeOffset"),
        pydantic.Field(alias="decodeOffset", description="The bytes offset of the end of the first decodable packet."),
    ] = None
    """
    The bytes offset of the end of the first decodable packet.
    """

    end_timestamp: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="endTimestamp"), pydantic.Field(alias="endTimestamp")
    ] = None
    frame_size: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="frameSize"),
        pydantic.Field(alias="frameSize", description="audio frame size"),
    ] = None
    """
    audio frame size
    """

    language: typing.Optional[str] = pydantic.Field(default=None)
    """
    Specifies the language of the audio stream as given in the metadata.
    """

    length: typing.Optional[float] = pydantic.Field(default=None)
    """
    audio length in seconds Note that when the VSI is from users videos, it is not guaranteed to be the same as transcode lengths and it could be 0 when the full VSI cannot compute the length from the source header and timestamps (for example when header and timestamps are too broken).
    """

    metadata: typing.Optional[typing.List[VideoClipInfo]] = pydantic.Field(default=None)
    """
    Metadata for audio elementary stream;
    """

    number_of_frames: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="numberOfFrames"),
        pydantic.Field(alias="numberOfFrames", description="Number of audio frames."),
    ] = None
    """
    Number of audio frames.
    """

    profile: typing.Optional[VideoVideoStreamInfoAudioStreamProfile] = None
    sample_rate: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sampleRate"),
        pydantic.Field(alias="sampleRate", description="audio sample rate"),
    ] = None
    """
    audio sample rate
    """

    sample_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="sampleSize"),
        pydantic.Field(
            alias="sampleSize",
            description="Number of meaningful bits per decoded audio sample. This is an implicit conceptual meaning. This is *NOT* the same as ffmpeg's internal sample format that is used when actually decoding with ffmpeg.",
        ),
    ] = None
    """
    Number of meaningful bits per decoded audio sample. This is an implicit conceptual meaning. This is *NOT* the same as ffmpeg's internal sample format that is used when actually decoding with ffmpeg.
    """

    start_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="startTimestamp"),
        pydantic.Field(alias="startTimestamp", description="Start/end timestamps of audio in ms."),
    ] = None
    """
    Start/end timestamps of audio in ms.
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
