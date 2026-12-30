

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_google_video_clip_info import VideoGoogleVideoClipInfo
from .video_video_clip_info import VideoVideoClipInfo
from .video_video_stream_info_audio_codec_id import VideoVideoStreamInfoAudioCodecId
from .video_video_stream_info_audio_stream import VideoVideoStreamInfoAudioStream
from .video_video_stream_info_container_id import VideoVideoStreamInfoContainerId
from .video_video_stream_info_data_stream import VideoVideoStreamInfoDataStream
from .video_video_stream_info_metadata import VideoVideoStreamInfoMetadata
from .video_video_stream_info_pix_fmt import VideoVideoStreamInfoPixFmt
from .video_video_stream_info_profile import VideoVideoStreamInfoProfile
from .video_video_stream_info_timed_text_stream import VideoVideoStreamInfoTimedTextStream
from .video_video_stream_info_video_codec_id import VideoVideoStreamInfoVideoCodecId
from .video_video_stream_info_video_interlace import VideoVideoStreamInfoVideoInterlace
from .video_video_stream_info_video_rotation import VideoVideoStreamInfoVideoRotation
from .video_video_stream_info_video_stream import VideoVideoStreamInfoVideoStream


class VideoVideoStreamInfo(UniversalBaseModel):
    """
    Note that when a VSI is from a user video, the information reflects the info in that source. Fields like lengths, fps, etc. are not guaranteed to be the same as those of transcodes. If the relevant info in source is too broken, the corresponding fields (e.g., lengths) could be unset or with the default value, meaning VSI cannot compute them from the given info. Next id: 84
    """

    audio_bitrate: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="audioBitrate"),
        pydantic.Field(alias="audioBitrate", description="audio bitrate in bits/s"),
    ] = None
    """
    audio bitrate in bits/s
    """

    audio_channels: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="audioChannels"),
        pydantic.Field(alias="audioChannels", description="audio channels"),
    ] = None
    """
    audio channels
    """

    audio_codec_id: typing_extensions.Annotated[
        typing.Optional[VideoVideoStreamInfoAudioCodecId],
        FieldMetadata(alias="audioCodecId"),
        pydantic.Field(
            alias="audioCodecId",
            description="Primary audio codec information Fields 15-20, 41-42, 48, 52-53 for audio will be obsolete soon. Please start using the new repeated audio_stream and video_stream. For now, audio_stream(0) will match these fields. Primary audio codec information starts:",
        ),
    ] = None
    """
    Primary audio codec information Fields 15-20, 41-42, 48, 52-53 for audio will be obsolete soon. Please start using the new repeated audio_stream and video_stream. For now, audio_stream(0) will match these fields. Primary audio codec information starts:
    """

    audio_end_timestamp: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="audioEndTimestamp"), pydantic.Field(alias="audioEndTimestamp")
    ] = None
    audio_frame_size: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="audioFrameSize"),
        pydantic.Field(alias="audioFrameSize", description="audio frame size"),
    ] = None
    """
    audio frame size
    """

    audio_length: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="audioLength"),
        pydantic.Field(
            alias="audioLength",
            description="audio length in seconds Note that when the VSI is from users videos, it is not guaranteed to be the same as transcode lengths and it could be 0 when the full VSI cannot compute the length from the source header and timestamps (for example when header and timestamps are too broken).",
        ),
    ] = None
    """
    audio length in seconds Note that when the VSI is from users videos, it is not guaranteed to be the same as transcode lengths and it could be 0 when the full VSI cannot compute the length from the source header and timestamps (for example when header and timestamps are too broken).
    """

    audio_number_of_frames: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="audioNumberOfFrames"),
        pydantic.Field(
            alias="audioNumberOfFrames",
            description="Number of audio frames. Ffmpeg does not report the number of frames accurately. video::TranscodedVideoFileInformation calls Google's analyzer to get information of both audio and video frame numbers.",
        ),
    ] = None
    """
    Number of audio frames. Ffmpeg does not report the number of frames accurately. video::TranscodedVideoFileInformation calls Google's analyzer to get information of both audio and video frame numbers.
    """

    audio_sample_rate: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="audioSampleRate"),
        pydantic.Field(alias="audioSampleRate", description="audio sample rate"),
    ] = None
    """
    audio sample rate
    """

    audio_sample_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="audioSampleSize"),
        pydantic.Field(
            alias="audioSampleSize",
            description="Number of meaningful bits per decoded audio sample. This is an implicit conceptual meaning. This is *NOT* the same as ffmpeg's internal sample format that is used when actually decoding with ffmpeg.",
        ),
    ] = None
    """
    Number of meaningful bits per decoded audio sample. This is an implicit conceptual meaning. This is *NOT* the same as ffmpeg's internal sample format that is used when actually decoding with ffmpeg.
    """

    audio_start_timestamp: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="audioStartTimestamp"), pydantic.Field(alias="audioStartTimestamp")
    ] = None
    audio_stream: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoVideoStreamInfoAudioStream]],
        FieldMetadata(alias="audioStream"),
        pydantic.Field(alias="audioStream"),
    ] = None
    audio_stream_codec_tag: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="audioStreamCodecTag"), pydantic.Field(alias="audioStreamCodecTag")
    ] = None
    av_distance: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="avDistance"),
        pydantic.Field(alias="avDistance", description="Audio-Video interleaving distance between packets (in bytes)"),
    ] = None
    """
    Audio-Video interleaving distance between packets (in bytes)
    """

    av_length: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="avLength"),
        pydantic.Field(
            alias="avLength",
            description="Audio and video length in seconds. It's the max of the audio and video length. Note that when the VSI is from users videos, it is not guaranteed to be the same as transcode lengths and it could be 0 when the full VSI cannot compute the length from the source header and timestamps (for example when header and timestamps are too broken).",
        ),
    ] = None
    """
    Audio and video length in seconds. It's the max of the audio and video length. Note that when the VSI is from users videos, it is not guaranteed to be the same as transcode lengths and it could be 0 when the full VSI cannot compute the length from the source header and timestamps (for example when header and timestamps are too broken).
    """

    average_video_fps: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="averageVideoFps"),
        pydantic.Field(alias="averageVideoFps", description="Average video fps from analyzing entire file."),
    ] = None
    """
    Average video fps from analyzing entire file.
    """

    build_label: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="buildLabel"),
        pydantic.Field(alias="buildLabel", description="Build label of the VSI mpm."),
    ] = None
    """
    Build label of the VSI mpm.
    """

    container_id: typing_extensions.Annotated[
        typing.Optional[VideoVideoStreamInfoContainerId],
        FieldMetadata(alias="containerId"),
        pydantic.Field(alias="containerId", description="Container Id."),
    ] = None
    """
    Container Id.
    """

    container_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="containerType"),
        pydantic.Field(alias="containerType", description="Name of the container format guessed by ffmpeg."),
    ] = None
    """
    Name of the container format guessed by ffmpeg.
    """

    contains_chapters: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="containsChapters"),
        pydantic.Field(alias="containsChapters", description="If the video contains chapters info."),
    ] = None
    """
    If the video contains chapters info.
    """

    data_stream: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoVideoStreamInfoDataStream]],
        FieldMetadata(alias="dataStream"),
        pydantic.Field(alias="dataStream"),
    ] = None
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

    file_header_fingerprint: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fileHeaderFingerprint"),
        pydantic.Field(alias="fileHeaderFingerprint", description="Input file header fingerprint"),
    ] = None
    """
    Input file header fingerprint
    """

    file_magic: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fileMagic"),
        pydantic.Field(
            alias="fileMagic",
            description="The file type string returned by libmagic, a third party library. It might accidentally include some user content. Some normal file_magic examples: -- RIFF (little-endian) data, AVI, 1016 x 696, 30.00 fps, video: XviD, audio: (stereo, 48000 Hz) -- MPEG sequence, v2, program multiplex -- ISO Media, MPEG v4 system, iTunes AVC-LC -- Microsoft Windows Movie Maker project file",
        ),
    ] = None
    """
    The file type string returned by libmagic, a third party library. It might accidentally include some user content. Some normal file_magic examples: -- RIFF (little-endian) data, AVI, 1016 x 696, 30.00 fps, video: XviD, audio: (stereo, 48000 Hz) -- MPEG sequence, v2, program multiplex -- ISO Media, MPEG v4 system, iTunes AVC-LC -- Microsoft Windows Movie Maker project file
    """

    file_modified_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fileModifiedTime"),
        pydantic.Field(alias="fileModifiedTime", description="Input file modification time"),
    ] = None
    """
    Input file modification time
    """

    file_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fileName"),
        pydantic.Field(
            alias="fileName", description="Input file name. DEPRECATED; don't expect the file name to be correct."
        ),
    ] = None
    """
    Input file name. DEPRECATED; don't expect the file name to be correct.
    """

    file_size: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fileSize"),
        pydantic.Field(alias="fileSize", description="Input file size in bytes"),
    ] = None
    """
    Input file size in bytes
    """

    file_type: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="fileType"),
        pydantic.Field(
            alias="fileType", description="High-level file type guessed by looking at the file headers and libmagic."
        ),
    ] = None
    """
    High-level file type guessed by looking at the file headers and libmagic.
    """

    google_video_clip_info: typing_extensions.Annotated[
        typing.Optional[VideoGoogleVideoClipInfo],
        FieldMetadata(alias="googleVideoClipInfo"),
        pydantic.Field(alias="googleVideoClipInfo", description="YT app created video information,"),
    ] = None
    """
    YT app created video information,
    """

    image_stream: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoVideoStreamInfoVideoStream]],
        FieldMetadata(alias="imageStream"),
        pydantic.Field(alias="imageStream"),
    ] = None
    is_asf: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isAsf"),
        pydantic.Field(alias="isAsf", description="True if the video is likely to be an ASF file."),
    ] = None
    """
    True if the video is likely to be an ASF file.
    """

    is_image_file: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isImageFile"),
        pydantic.Field(
            alias="isImageFile",
            description="True if the video is actually an image file (JPEG, PNG, GIF, etc) and not a video file.",
        ),
    ] = None
    """
    True if the video is actually an image file (JPEG, PNG, GIF, etc) and not a video file.
    """

    is_video_insane_size: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isVideoInsaneSize"),
        pydantic.Field(
            alias="isVideoInsaneSize",
            description="Check if a video size insane or not. It is set if the input file is an MOV file.",
        ),
    ] = None
    """
    Check if a video size insane or not. It is set if the input file is an MOV file.
    """

    level: typing.Optional[int] = None
    metadata: typing.Optional[VideoVideoStreamInfoMetadata] = None
    num_audio_streams: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numAudioStreams"),
        pydantic.Field(alias="numAudioStreams", description="Total number of audio streams in the file"),
    ] = None
    """
    Total number of audio streams in the file
    """

    num_data_streams: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numDataStreams"),
        pydantic.Field(alias="numDataStreams", description="Total number of data streams in the file"),
    ] = None
    """
    Total number of data streams in the file
    """

    num_image_streams: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numImageStreams"),
        pydantic.Field(alias="numImageStreams", description="Total number of image streams in the file"),
    ] = None
    """
    Total number of image streams in the file
    """

    num_timedtext_streams: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numTimedtextStreams"),
        pydantic.Field(alias="numTimedtextStreams", description="Total number of timedtext streams in the file"),
    ] = None
    """
    Total number of timedtext streams in the file
    """

    num_video_streams: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numVideoStreams"),
        pydantic.Field(alias="numVideoStreams", description="Total number of video streams in the file"),
    ] = None
    """
    Total number of video streams in the file
    """

    parsed_by_ffmpeg: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="parsedByFfmpeg"),
        pydantic.Field(
            alias="parsedByFfmpeg",
            description="If this field is not set, then only base video file information has been generated (and ffmpeg parsing hasn't yet been done). If this is set to 'false', then ffmpeg failed to parse the file - otherwise it will set to 'true'",
        ),
    ] = None
    """
    If this field is not set, then only base video file information has been generated (and ffmpeg parsing hasn't yet been done). If this is set to 'false', then ffmpeg failed to parse the file - otherwise it will set to 'true'
    """

    parsed_by_in_house_parsers: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="parsedByInHouseParsers"),
        pydantic.Field(
            alias="parsedByInHouseParsers",
            description="True if the file was successfully parsed by in-house parsers. Unset if parsing wasn't attepmted.",
        ),
    ] = None
    """
    True if the file was successfully parsed by in-house parsers. Unset if parsing wasn't attepmted.
    """

    partial_file: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="partialFile"),
        pydantic.Field(
            alias="partialFile",
            description="By default we assume that the entire file was given computing the VSI - if that is not true this flag should be set to true.",
        ),
    ] = None
    """
    By default we assume that the entire file was given computing the VSI - if that is not true this flag should be set to true.
    """

    pix_fmt: typing_extensions.Annotated[
        typing.Optional[VideoVideoStreamInfoPixFmt],
        FieldMetadata(alias="pixFmt"),
        pydantic.Field(alias="pixFmt", description="Pixel format for the video stream."),
    ] = None
    """
    Pixel format for the video stream.
    """

    profile: typing.Optional[VideoVideoStreamInfoProfile] = pydantic.Field(default=None)
    """
    video profile
    """

    timedtext_stream: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoVideoStreamInfoTimedTextStream]],
        FieldMetadata(alias="timedtextStream"),
        pydantic.Field(alias="timedtextStream"),
    ] = None
    video_bitrate: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="videoBitrate"),
        pydantic.Field(alias="videoBitrate", description="video bitrate in bits/s"),
    ] = None
    """
    video bitrate in bits/s
    """

    video_clip_info: typing_extensions.Annotated[
        typing.Optional[VideoVideoClipInfo],
        FieldMetadata(alias="videoClipInfo"),
        pydantic.Field(
            alias="videoClipInfo", description="Video clip information, such as copyright, title, and author."
        ),
    ] = None
    """
    Video clip information, such as copyright, title, and author.
    """

    video_codec_id: typing_extensions.Annotated[
        typing.Optional[VideoVideoStreamInfoVideoCodecId],
        FieldMetadata(alias="videoCodecId"),
        pydantic.Field(
            alias="videoCodecId",
            description="Primary video codec information Fields 1-2, 4-10, 28, 37, 44, 49, 51, 54-55, 57-62, 69 will be obsolete soon. Please start using the new repeated video_stream. For now, video_stream(0) will match these fields. Note however that some of the fields in VideoStream are not populated correctly yet in videostreaminfo.cc, but that will be handled gradually.",
        ),
    ] = None
    """
    Primary video codec information Fields 1-2, 4-10, 28, 37, 44, 49, 51, 54-55, 57-62, 69 will be obsolete soon. Please start using the new repeated video_stream. For now, video_stream(0) will match these fields. Note however that some of the fields in VideoStream are not populated correctly yet in videostreaminfo.cc, but that will be handled gradually.
    """

    video_end_timestamp: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="videoEndTimestamp"), pydantic.Field(alias="videoEndTimestamp")
    ] = None
    video_fps: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="videoFps"),
        pydantic.Field(
            alias="videoFps",
            description="video frame per second, obtained by parsing video header information. It could be inaccurate for some types of codecs, notably, WMV, ASF, and FLV. It will be inaccurate for videos that does not have constant frame rate since it is the smallest framerate that can accurately represent all timestamps (see ffmpeg doc for AVStream.r_frame_rate). Also frame rate can be parsed from headers and can be wrong if it is not available there since ffmpeg uses a heuristic for determining it.",
        ),
    ] = None
    """
    video frame per second, obtained by parsing video header information. It could be inaccurate for some types of codecs, notably, WMV, ASF, and FLV. It will be inaccurate for videos that does not have constant frame rate since it is the smallest framerate that can accurately represent all timestamps (see ffmpeg doc for AVStream.r_frame_rate). Also frame rate can be parsed from headers and can be wrong if it is not available there since ffmpeg uses a heuristic for determining it.
    """

    video_frame_size: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="videoFrameSize"),
        pydantic.Field(alias="videoFrameSize", description="video frame size"),
    ] = None
    """
    video frame size
    """

    video_has_b_frames: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="videoHasBFrames"),
        pydantic.Field(alias="videoHasBFrames", description="video has b frames"),
    ] = None
    """
    video has b frames
    """

    video_has_fragments: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="videoHasFragments"),
        pydantic.Field(alias="videoHasFragments", description="video (MOV) has fragments"),
    ] = None
    """
    video (MOV) has fragments
    """

    video_has_leading_moov_atom: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="videoHasLeadingMoovAtom"),
        pydantic.Field(
            alias="videoHasLeadingMoovAtom",
            description="video (MOV) has moov atom before mdat atom allowing streaming transcoding",
        ),
    ] = None
    """
    video (MOV) has moov atom before mdat atom allowing streaming transcoding
    """

    video_has_non_monotonic_dts: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="videoHasNonMonotonicDts"),
        pydantic.Field(alias="videoHasNonMonotonicDts", description="video has non-monotonic DTS (potential problem)"),
    ] = None
    """
    video has non-monotonic DTS (potential problem)
    """

    video_has_non_monotonic_pts: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="videoHasNonMonotonicPts"),
        pydantic.Field(alias="videoHasNonMonotonicPts", description="video has non-monotonic PTS."),
    ] = None
    """
    video has non-monotonic PTS.
    """

    video_has_non_zero_start_edit_list: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="videoHasNonZeroStartEditList"),
        pydantic.Field(
            alias="videoHasNonZeroStartEditList",
            description="video (MOV) has a possibly av desync issue due to edit lists not starting at 0",
        ),
    ] = None
    """
    video (MOV) has a possibly av desync issue due to edit lists not starting at 0
    """

    video_has_possible_open_gop: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="videoHasPossibleOpenGop"),
        pydantic.Field(alias="videoHasPossibleOpenGop", description="video has possible open GOP"),
    ] = None
    """
    video has possible open GOP
    """

    video_has_variable_aspect_ratio: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="videoHasVariableAspectRatio"),
        pydantic.Field(
            alias="videoHasVariableAspectRatio", description="video has frames with different aspect ratios."
        ),
    ] = None
    """
    video has frames with different aspect ratios.
    """

    video_height: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="videoHeight"), pydantic.Field(alias="videoHeight")
    ] = None
    video_interlace: typing_extensions.Annotated[
        typing.Optional[VideoVideoStreamInfoVideoInterlace],
        FieldMetadata(alias="videoInterlace"),
        pydantic.Field(alias="videoInterlace", description="Information on interlaced video."),
    ] = None
    """
    Information on interlaced video.
    """

    video_length: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="videoLength"),
        pydantic.Field(
            alias="videoLength",
            description="video length in seconds Note that when the VSI is from users videos, it is not guaranteed to be the same as transcode lengths and it could be 0 when the full VSI cannot compute the length from the source header and timestamps (for example when header and timestamps are too broken).",
        ),
    ] = None
    """
    video length in seconds Note that when the VSI is from users videos, it is not guaranteed to be the same as transcode lengths and it could be 0 when the full VSI cannot compute the length from the source header and timestamps (for example when header and timestamps are too broken).
    """

    video_number_of_frames: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="videoNumberOfFrames"),
        pydantic.Field(
            alias="videoNumberOfFrames",
            description="Number of Video frames Warning: running video::FfmpegVideoFileInformation() won't set this info Ffmpeg tool does not report the number of frames accurately. We can't rely on fps and video length. So we will set this after we processed every frame using the filter framework",
        ),
    ] = None
    """
    Number of Video frames Warning: running video::FfmpegVideoFileInformation() won't set this info Ffmpeg tool does not report the number of frames accurately. We can't rely on fps and video length. So we will set this after we processed every frame using the filter framework
    """

    video_number_of_invisible_frames: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="videoNumberOfInvisibleFrames"),
        pydantic.Field(
            alias="videoNumberOfInvisibleFrames",
            description="Invisible frame count Keep a count of frames that are not displayed should the full frame count be needed for the video stream. The only codec currently reporting this value is VP8 with alternate reference frames enabled",
        ),
    ] = None
    """
    Invisible frame count Keep a count of frames that are not displayed should the full frame count be needed for the video stream. The only codec currently reporting this value is VP8 with alternate reference frames enabled
    """

    video_pixel_aspect_ratio: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="videoPixelAspectRatio"),
        pydantic.Field(alias="videoPixelAspectRatio", description="video pixel aspect ratio"),
    ] = None
    """
    video pixel aspect ratio
    """

    video_rotation: typing_extensions.Annotated[
        typing.Optional[VideoVideoStreamInfoVideoRotation],
        FieldMetadata(alias="videoRotation"),
        pydantic.Field(alias="videoRotation", description="Is the video rotated ?"),
    ] = None
    """
    Is the video rotated ?
    """

    video_start_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="videoStartTimestamp"),
        pydantic.Field(alias="videoStartTimestamp", description="Start/end timestamps of audio/video in ms."),
    ] = None
    """
    Start/end timestamps of audio/video in ms.
    """

    video_stream: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoVideoStreamInfoVideoStream]],
        FieldMetadata(alias="videoStream"),
        pydantic.Field(alias="videoStream"),
    ] = None
    video_stream_codec_tag: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="videoStreamCodecTag"), pydantic.Field(alias="videoStreamCodecTag")
    ] = None
    video_width: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="videoWidth"),
        pydantic.Field(alias="videoWidth", description="source video width and height"),
    ] = None
    """
    source video width and height
    """

    videostreaminfo_version: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="videostreaminfoVersion"),
        pydantic.Field(
            alias="videostreaminfoVersion",
            description="Version number of the videostreaminfo application that generated this protobuf.",
        ),
    ] = None
    """
    Version number of the videostreaminfo application that generated this protobuf.
    """

    y_psnr: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="yPsnr"),
        pydantic.Field(alias="yPsnr", description="Luma PSNR of the transcoded file."),
    ] = None
    """
    Luma PSNR of the transcoded file.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
