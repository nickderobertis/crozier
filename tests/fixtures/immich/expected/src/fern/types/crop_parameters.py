

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CropParameters(UniversalBaseModel):
    height: int = pydantic.Field()
    """
    Height of the crop
    """

    width: int = pydantic.Field()
    """
    Width of the crop
    """

    x: int = pydantic.Field()
    """
    Top-Left X coordinate of crop
    """

    y: int = pydantic.Field()
    """
    Top-Left Y coordinate of crop
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
