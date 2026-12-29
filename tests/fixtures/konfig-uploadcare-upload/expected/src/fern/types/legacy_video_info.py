

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .legacy_video_info_audio import LegacyVideoInfoAudio
from .legacy_video_info_video import LegacyVideoInfoVideo


class LegacyVideoInfo(UniversalBaseModel):
    """
    Video metadata.
    """

    duration: typing.Optional[float] = pydantic.Field(default=None)
    """
    Video file's duration in milliseconds.
    """

    format: typing.Optional[str] = pydantic.Field(default=None)
    """
    Video file's format.
    """

    bitrate: typing.Optional[float] = pydantic.Field(default=None)
    """
    Video file's bitrate.
    """

    audio: typing.Optional[LegacyVideoInfoAudio] = pydantic.Field(default=None)
    """
    Audio stream's metadata.
    """

    video: typing.Optional[LegacyVideoInfoVideo] = pydantic.Field(default=None)
    """
    Video stream's metadata.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
