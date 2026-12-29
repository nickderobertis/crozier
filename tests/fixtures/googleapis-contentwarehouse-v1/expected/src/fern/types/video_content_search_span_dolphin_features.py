

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class VideoContentSearchSpanDolphinFeatures(UniversalBaseModel):
    passage: typing.Optional[str] = pydantic.Field(default=None)
    """
    The text passage from ASR.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The title of the video.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
