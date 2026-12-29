

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .video_props_type import VideoPropsType


class VideoProps(UniversalBaseModel):
    type: typing.Optional[VideoPropsType] = None
    duration_ms: typing.Optional[float] = pydantic.Field(default=None)
    """
    The duration of the video in milliseconds
    """

    fps: typing.Optional[float] = pydantic.Field(default=None)
    """
    The frame rate of the video
    """

    frame_count: typing.Optional[float] = pydantic.Field(default=None)
    """
    The number of frames in the video
    """

    width: typing.Optional[float] = pydantic.Field(default=None)
    """
    The width of the video
    """

    height: typing.Optional[float] = pydantic.Field(default=None)
    """
    The height of the video
    """

    channels: typing.Optional[float] = pydantic.Field(default=None)
    """
    The number of channels in the video
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
