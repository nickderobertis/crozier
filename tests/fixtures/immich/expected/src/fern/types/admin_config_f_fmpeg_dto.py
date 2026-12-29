

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .admin_config_f_fmpeg_realtime_dto import AdminConfigFFmpegRealtimeDto
from .audio_codec import AudioCodec
from .cq_mode import CqMode
from .tone_mapping import ToneMapping
from .transcode_hw_accel import TranscodeHwAccel
from .transcode_policy import TranscodePolicy
from .video_codec import VideoCodec
from .video_container import VideoContainer


class AdminConfigFFmpegDto(UniversalBaseModel):
    accel: TranscodeHwAccel
    accel_decode: typing_extensions.Annotated[
        bool, FieldMetadata(alias="accelDecode"), pydantic.Field(alias="accelDecode", description="Accelerated decode")
    ]
    """
    Accelerated decode
    """

    accepted_audio_codecs: typing_extensions.Annotated[
        typing.List[AudioCodec],
        FieldMetadata(alias="acceptedAudioCodecs"),
        pydantic.Field(alias="acceptedAudioCodecs", description="Accepted audio codecs"),
    ]
    """
    Accepted audio codecs
    """

    accepted_containers: typing_extensions.Annotated[
        typing.List[VideoContainer],
        FieldMetadata(alias="acceptedContainers"),
        pydantic.Field(alias="acceptedContainers", description="Accepted containers"),
    ]
    """
    Accepted containers
    """

    accepted_video_codecs: typing_extensions.Annotated[
        typing.List[VideoCodec],
        FieldMetadata(alias="acceptedVideoCodecs"),
        pydantic.Field(alias="acceptedVideoCodecs", description="Accepted video codecs"),
    ]
    """
    Accepted video codecs
    """

    bframes: int = pydantic.Field()
    """
    B-frames
    """

    cq_mode: typing_extensions.Annotated[CqMode, FieldMetadata(alias="cqMode"), pydantic.Field(alias="cqMode")]
    crf: int = pydantic.Field()
    """
    CRF
    """

    gop_size: typing_extensions.Annotated[
        int, FieldMetadata(alias="gopSize"), pydantic.Field(alias="gopSize", description="GOP size")
    ]
    """
    GOP size
    """

    max_bitrate: typing_extensions.Annotated[
        str, FieldMetadata(alias="maxBitrate"), pydantic.Field(alias="maxBitrate", description="Max bitrate")
    ]
    """
    Max bitrate
    """

    preferred_hw_device: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="preferredHwDevice"),
        pydantic.Field(alias="preferredHwDevice", description="Preferred hardware device"),
    ]
    """
    Preferred hardware device
    """

    preset: str = pydantic.Field()
    """
    Preset
    """

    realtime: AdminConfigFFmpegRealtimeDto
    refs: int = pydantic.Field()
    """
    References
    """

    target_audio_codec: typing_extensions.Annotated[
        AudioCodec, FieldMetadata(alias="targetAudioCodec"), pydantic.Field(alias="targetAudioCodec")
    ]
    target_resolution: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="targetResolution"),
        pydantic.Field(alias="targetResolution", description="Target resolution"),
    ]
    """
    Target resolution
    """

    target_video_codec: typing_extensions.Annotated[
        VideoCodec, FieldMetadata(alias="targetVideoCodec"), pydantic.Field(alias="targetVideoCodec")
    ]
    temporal_aq: typing_extensions.Annotated[
        bool, FieldMetadata(alias="temporalAQ"), pydantic.Field(alias="temporalAQ", description="Temporal AQ")
    ]
    """
    Temporal AQ
    """

    threads: int = pydantic.Field()
    """
    Threads
    """

    tonemap: ToneMapping
    transcode: TranscodePolicy
    two_pass: typing_extensions.Annotated[
        bool, FieldMetadata(alias="twoPass"), pydantic.Field(alias="twoPass", description="Two pass")
    ]
    """
    Two pass
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
