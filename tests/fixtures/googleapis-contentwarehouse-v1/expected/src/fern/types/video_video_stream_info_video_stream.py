

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_clip_info import VideoClipInfo
from .video_closed_captions import VideoClosedCaptions
from .video_do_vi_decoder_configuration import VideoDoViDecoderConfiguration
from .video_file_color_info import VideoFileColorInfo
from .video_file_content_light_level import VideoFileContentLightLevel
from .video_file_hdr10plus_stats import VideoFileHdr10PlusStats
from .video_file_mastering_display_metadata import VideoFileMasteringDisplayMetadata
from .video_file_spherical_metadata import VideoFileSphericalMetadata
from .video_rational32 import VideoRational32
from .video_sei_message import VideoSeiMessage
from .video_user_data_registered_itu_tt35 import VideoUserDataRegisteredItuTt35
from .video_user_data_unregistered import VideoUserDataUnregistered
from .video_video_stream_info_video_stream_clean_aperture import VideoVideoStreamInfoVideoStreamCleanAperture
from .video_video_stream_info_video_stream_codec_id import VideoVideoStreamInfoVideoStreamCodecId
from .video_video_stream_info_video_stream_flip import VideoVideoStreamInfoVideoStreamFlip
from .video_video_stream_info_video_stream_interlace import VideoVideoStreamInfoVideoStreamInterlace
from .video_video_stream_info_video_stream_pix_fmt import VideoVideoStreamInfoVideoStreamPixFmt
from .video_video_stream_info_video_stream_profile import VideoVideoStreamInfoVideoStreamProfile
from .video_video_stream_info_video_stream_rotation import VideoVideoStreamInfoVideoStreamRotation
from .video_video_stream_info_video_stream_statistics import VideoVideoStreamInfoVideoStreamStatistics


class VideoVideoStreamInfoVideoStream(UniversalBaseModel):
    """
    TODO(yanghu) add 25/50/75 percentiles of FPS to have a 5 number summary. Next id: 48
    """

    average_fps: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="averageFps"),
        pydantic.Field(
            alias="averageFps",
            description="This represents the canonical frame rate of the video. This is named average_fps for historical reasons, and may not actually be the arithmetic mean. For variable frame rate videos, the algorithm may change again in future. Currently, full vsi set it with arithmetic mean, and partial vsi set it with median.",
        ),
    ] = None
    """
    This represents the canonical frame rate of the video. This is named average_fps for historical reasons, and may not actually be the arithmetic mean. For variable frame rate videos, the algorithm may change again in future. Currently, full vsi set it with arithmetic mean, and partial vsi set it with median.
    """

    bitrate: typing.Optional[str] = pydantic.Field(default=None)
    """
    video bitrate in bits/s
    """

    bitstream_color_info: typing_extensions.Annotated[
        typing.Optional[VideoFileColorInfo],
        FieldMetadata(alias="bitstreamColorInfo"),
        pydantic.Field(
            alias="bitstreamColorInfo",
            description="Contains the color information obtained after inspection of the bitstream in cases where there may be inconsistencies between container and coded bitstream that are resolved in favor of the container.",
        ),
    ] = None
    """
    Contains the color information obtained after inspection of the bitstream in cases where there may be inconsistencies between container and coded bitstream that are resolved in favor of the container.
    """

    clean_aperture: typing_extensions.Annotated[
        typing.Optional[VideoVideoStreamInfoVideoStreamCleanAperture],
        FieldMetadata(alias="cleanAperture"),
        pydantic.Field(alias="cleanAperture"),
    ] = None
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

    closed_captions: typing_extensions.Annotated[
        typing.Optional[VideoClosedCaptions],
        FieldMetadata(alias="closedCaptions"),
        pydantic.Field(alias="closedCaptions"),
    ] = None
    closed_gop_size: typing_extensions.Annotated[
        typing.Optional[VideoVideoStreamInfoVideoStreamStatistics],
        FieldMetadata(alias="closedGopSize"),
        pydantic.Field(
            alias="closedGopSize",
            description="closed_gop_size refers to chunkable boundaries for each specified codec and may actually contain one or more GOPs, e.g. for H.264, closed_gop_size will denote the distance (frame count) between two IDR frames.",
        ),
    ] = None
    """
    closed_gop_size refers to chunkable boundaries for each specified codec and may actually contain one or more GOPs, e.g. for H.264, closed_gop_size will denote the distance (frame count) between two IDR frames.
    """

    codec_fourcc: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="codecFourcc"), pydantic.Field(alias="codecFourcc")
    ] = None
    codec_id: typing_extensions.Annotated[
        typing.Optional[VideoVideoStreamInfoVideoStreamCodecId],
        FieldMetadata(alias="codecId"),
        pydantic.Field(alias="codecId", description="Primary video codec information"),
    ] = None
    """
    Primary video codec information
    """

    codec_string: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="codecString"),
        pydantic.Field(alias="codecString", description="RFC6381 Codec string."),
    ] = None
    """
    RFC6381 Codec string.
    """

    color_info: typing_extensions.Annotated[
        typing.Optional[VideoFileColorInfo], FieldMetadata(alias="colorInfo"), pydantic.Field(alias="colorInfo")
    ] = None
    content_light_level: typing_extensions.Annotated[
        typing.Optional[VideoFileContentLightLevel],
        FieldMetadata(alias="contentLightLevel"),
        pydantic.Field(alias="contentLightLevel"),
    ] = None
    decode_offset: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="decodeOffset"),
        pydantic.Field(alias="decodeOffset", description="The bytes offset of the end of the first decodable packet."),
    ] = None
    """
    The bytes offset of the end of the first decodable packet.
    """

    display_height: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="displayHeight"), pydantic.Field(alias="displayHeight")
    ] = None
    display_width: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="displayWidth"),
        pydantic.Field(
            alias="displayWidth",
            description="final display video width and height if explicitly set in the video otherwise this can be calculated from source width/height and video_pixel_aspect_ratio",
        ),
    ] = None
    """
    final display video width and height if explicitly set in the video otherwise this can be calculated from source width/height and video_pixel_aspect_ratio
    """

    dovi_configuration: typing_extensions.Annotated[
        typing.Optional[VideoDoViDecoderConfiguration],
        FieldMetadata(alias="doviConfiguration"),
        pydantic.Field(alias="doviConfiguration", description="Dolby Vision configuration if stream is compatible."),
    ] = None
    """
    Dolby Vision configuration if stream is compatible.
    """

    end_timestamp: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="endTimestamp"), pydantic.Field(alias="endTimestamp")
    ] = None
    flip: typing.Optional[VideoVideoStreamInfoVideoStreamFlip] = pydantic.Field(default=None)
    """
    Should the video be mirrored horizontally / vertically? When rotation and flip both are present for a video, it is assumed that the flip is applied first, and then the rotation.
    """

    fps: typing.Optional[float] = pydantic.Field(default=None)
    """
    video frame per second, obtained by parsing video header information. It could be inaccurate for some types of codecs, notably, WMV, ASF, and FLV. It will be inaccurate for videos that does not have constant frame rate since it is the smallest framerate that can accurately represent all timestamps (see ffmpeg doc for AVStream.r_frame_rate). Also frame rate can be parsed from headers and can be wrong if it is not available there since ffmpeg uses a heuristic for determining it.
    """

    frame_size: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="frameSize"),
        pydantic.Field(alias="frameSize", description="video frame size"),
    ] = None
    """
    video frame size
    """

    gop_size: typing_extensions.Annotated[
        typing.Optional[VideoVideoStreamInfoVideoStreamStatistics],
        FieldMetadata(alias="gopSize"),
        pydantic.Field(alias="gopSize", description="Statistics about gop sizes of the video."),
    ] = None
    """
    Statistics about gop sizes of the video.
    """

    has_b_frames: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasBFrames"),
        pydantic.Field(alias="hasBFrames", description="video has b frames"),
    ] = None
    """
    video has b frames
    """

    hdr10plus_stats: typing_extensions.Annotated[
        typing.Optional[VideoFileHdr10PlusStats],
        FieldMetadata(alias="hdr10PlusStats"),
        pydantic.Field(alias="hdr10PlusStats", description="Stats on HDR10+ over video frames."),
    ] = None
    """
    Stats on HDR10+ over video frames.
    """

    height: typing.Optional[int] = None
    interlace: typing.Optional[VideoVideoStreamInfoVideoStreamInterlace] = pydantic.Field(default=None)
    """
    Information on interlaced video.
    """

    is_insane_size: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isInsaneSize"),
        pydantic.Field(
            alias="isInsaneSize",
            description="Check if a video size insane or not. It is set if the input file is an MOV file.",
        ),
    ] = None
    """
    Check if a video size insane or not. It is set if the input file is an MOV file.
    """

    itu_tt35: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoUserDataRegisteredItuTt35]],
        FieldMetadata(alias="ituTT35"),
        pydantic.Field(alias="ituTT35", description="User data registered Itu-T T.35 SEI message"),
    ] = None
    """
    User data registered Itu-T T.35 SEI message
    """

    length: typing.Optional[float] = pydantic.Field(default=None)
    """
    video length in seconds Note that when the VSI is from users videos, it is not guaranteed to be the same as transcode lengths and it could be 0 when the full VSI cannot compute the length from the source header and timestamps (for example when header and timestamps are too broken).
    """

    level: typing.Optional[int] = None
    mastering_display_metadata: typing_extensions.Annotated[
        typing.Optional[VideoFileMasteringDisplayMetadata],
        FieldMetadata(alias="masteringDisplayMetadata"),
        pydantic.Field(alias="masteringDisplayMetadata"),
    ] = None
    max_fps: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="maxFps"),
        pydantic.Field(
            alias="maxFps", description="Maximum instantaneous frame rate seen from analyzing the entire stream."
        ),
    ] = None
    """
    Maximum instantaneous frame rate seen from analyzing the entire stream.
    """

    metadata: typing.Optional[typing.List[VideoClipInfo]] = pydantic.Field(default=None)
    """
    Metadata for video elementary stream;
    """

    min_fps: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="minFps"),
        pydantic.Field(
            alias="minFps", description="Minimum instantaneous frame rate seen from analyzing the entire stream."
        ),
    ] = None
    """
    Minimum instantaneous frame rate seen from analyzing the entire stream.
    """

    number_of_frames: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="numberOfFrames"),
        pydantic.Field(alias="numberOfFrames", description="Number of video frames."),
    ] = None
    """
    Number of video frames.
    """

    number_of_invisible_frames: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numberOfInvisibleFrames"),
        pydantic.Field(
            alias="numberOfInvisibleFrames",
            description="Invisible frame count Keep a count of frames that are not displayed should the full frame count be needed for the video stream. The only codec currently reporting this value is VP8 with alternate reference frames enabled",
        ),
    ] = None
    """
    Invisible frame count Keep a count of frames that are not displayed should the full frame count be needed for the video stream. The only codec currently reporting this value is VP8 with alternate reference frames enabled
    """

    pix_fmt: typing_extensions.Annotated[
        typing.Optional[VideoVideoStreamInfoVideoStreamPixFmt],
        FieldMetadata(alias="pixFmt"),
        pydantic.Field(alias="pixFmt", description="Pixel format for the video stream."),
    ] = None
    """
    Pixel format for the video stream.
    """

    pixel_aspect_ratio: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="pixelAspectRatio"),
        pydantic.Field(alias="pixelAspectRatio", description="video pixel aspect ratio"),
    ] = None
    """
    video pixel aspect ratio
    """

    profile: typing.Optional[VideoVideoStreamInfoVideoStreamProfile] = None
    rational_fps: typing_extensions.Annotated[
        typing.Optional[VideoRational32],
        FieldMetadata(alias="rationalFps"),
        pydantic.Field(
            alias="rationalFps", description="The nominal frame rate ('fps' field) represented as a fraction."
        ),
    ] = None
    """
    The nominal frame rate ('fps' field) represented as a fraction.
    """

    rotation: typing.Optional[VideoVideoStreamInfoVideoStreamRotation] = pydantic.Field(default=None)
    """
    Is the video rotated ?
    """

    sei_message: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoSeiMessage]],
        FieldMetadata(alias="seiMessage"),
        pydantic.Field(
            alias="seiMessage",
            description="video SEI payload types and total payload size of a type this is only for H.264 and H.265",
        ),
    ] = None
    """
    video SEI payload types and total payload size of a type this is only for H.264 and H.265
    """

    spherical: typing.Optional[VideoFileSphericalMetadata] = pydantic.Field(default=None)
    """
    Optional spherical video information.
    """

    start_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="startTimestamp"),
        pydantic.Field(alias="startTimestamp", description="Start/end timestamps of audio/video in ms."),
    ] = None
    """
    Start/end timestamps of audio/video in ms.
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

    user_data_unregistered: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoUserDataUnregistered]],
        FieldMetadata(alias="userDataUnregistered"),
        pydantic.Field(alias="userDataUnregistered", description="User data unregistered SEI message"),
    ] = None
    """
    User data unregistered SEI message
    """

    width: typing.Optional[int] = pydantic.Field(default=None)
    """
    source video width and height
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
