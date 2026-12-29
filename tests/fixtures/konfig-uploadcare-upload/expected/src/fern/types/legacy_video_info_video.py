

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LegacyVideoInfoVideo(UniversalBaseModel):
    """
    Video stream's metadata.
    """

    height: typing.Optional[float] = pydantic.Field(default=None)
    """
    Video stream's image height.
    """

    width: typing.Optional[float] = pydantic.Field(default=None)
    """
    Video stream's image width.
    """

    frame_rate: typing.Optional[float] = pydantic.Field(default=None)
    """
    Video stream's frame rate.
    """

    bitrate: typing.Optional[float] = pydantic.Field(default=None)
    """
    Video stream's bitrate.
    """

    codec: typing.Optional[str] = pydantic.Field(default=None)
    """
    Video stream codec.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
