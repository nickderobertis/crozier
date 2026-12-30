

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .hls_video_resolution import HlsVideoResolution
from .video_codec import VideoCodec


class AdminConfigFFmpegRealtimeDto(UniversalBaseModel):
    enabled: bool = pydantic.Field()
    """
    Enable real-time HLS transcoding (alpha)
    """

    resolutions: typing.List[HlsVideoResolution] = pydantic.Field()
    """
    Resolutions to use for real-time HLS transcoding
    """

    video_codecs: typing_extensions.Annotated[
        typing.List[VideoCodec],
        FieldMetadata(alias="videoCodecs"),
        pydantic.Field(alias="videoCodecs", description="Video codecs to use for real-time HLS transcoding"),
    ]
    """
    Video codecs to use for real-time HLS transcoding
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
