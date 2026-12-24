

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class KlingVideoResult(UniversalBaseModel):
    duration: typing.Optional[str] = pydantic.Field(default=None)
    """
    Total video duration in seconds
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Generated video ID
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    URL for generated video
    """

    watermark_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    URL for generated video with watermark, hotlink protection format
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
