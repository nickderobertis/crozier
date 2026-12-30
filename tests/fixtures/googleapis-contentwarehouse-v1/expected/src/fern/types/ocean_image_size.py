

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class OceanImageSize(UniversalBaseModel):
    """
    Size info of an image.
    """

    height: typing.Optional[int] = pydantic.Field(default=None)
    """
    pixels
    """

    width: typing.Optional[int] = pydantic.Field(default=None)
    """
    pixels
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
