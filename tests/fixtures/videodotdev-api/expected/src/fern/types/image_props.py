

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ImageProps(UniversalBaseModel):
    width: typing.Optional[float] = pydantic.Field(default=None)
    """
    The width of the image
    """

    height: typing.Optional[float] = pydantic.Field(default=None)
    """
    The height of the image
    """

    channels: typing.Optional[float] = pydantic.Field(default=None)
    """
    The number of channels in the image
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
