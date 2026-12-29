

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CssAttribute(UniversalBaseModel):
    background_color: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="background-color"), pydantic.Field(alias="background-color")
    ] = None
    background_image: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="background-image"), pydantic.Field(alias="background-image")
    ] = None
    border_color: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="border-color"), pydantic.Field(alias="border-color")
    ] = None
    border_style: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="border-style"), pydantic.Field(alias="border-style")
    ] = None
    border_width: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="border-width"), pydantic.Field(alias="border-width")
    ] = None
    color: typing.Optional[str] = None
    font_size: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="font-size"), pydantic.Field(alias="font-size")
    ] = None
    font_weight: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="font-weight"), pydantic.Field(alias="font-weight")
    ] = None
    height: typing.Optional[str] = None
    position: typing.Optional[str] = None
    width: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
