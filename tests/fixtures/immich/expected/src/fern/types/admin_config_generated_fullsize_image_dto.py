

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .image_format import ImageFormat


class AdminConfigGeneratedFullsizeImageDto(UniversalBaseModel):
    enabled: bool = pydantic.Field()
    """
    Enabled
    """

    format: ImageFormat
    progressive: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Progressive
    """

    quality: int = pydantic.Field()
    """
    Quality
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
