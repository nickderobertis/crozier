

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .video_info_audio_item import VideoInfoAudioItem
from .video_info_video_item import VideoInfoVideoItem


class VideoInfo(UniversalBaseModel):
    """
    Video metadata.
    """

    duration: typing.Optional[int] = pydantic.Field(default=None)
    """
    Video file's duration in milliseconds.
    """

    format: str = pydantic.Field()
    """
    Video file's format.
    """

    bitrate: typing.Optional[int] = pydantic.Field(default=None)
    """
    Video file's bitrate.
    """

    audio: typing.List[VideoInfoAudioItem]
    video: typing.List[VideoInfoVideoItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
