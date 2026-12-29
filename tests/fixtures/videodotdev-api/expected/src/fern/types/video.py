

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .media_base import MediaBase
from .video_props import VideoProps


class Video(MediaBase):
    media_info: typing.Optional[VideoProps] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
