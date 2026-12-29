

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .image import Image
from .logo import Logo


class ExtendedDisplay(UniversalBaseModel):
    name: typing.Optional[str] = None
    locale: typing.Optional[str] = None
    logo: typing.Optional[Logo] = None
    description: typing.Optional[str] = None
    background_color: typing.Optional[str] = None
    background_image: typing.Optional[Image] = None
    text_color: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
