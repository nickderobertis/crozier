

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .audio_video_media_info import AudioVideoMediaInfo
from .media_base import MediaBase


class AudioVideo(MediaBase):
    media_info: typing.Optional[AudioVideoMediaInfo] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
