

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .type import Type


class PrecisionModel(UniversalBaseModel):
    scale: typing.Optional[float] = None
    maximum_significant_digits: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maximumSignificantDigits"),
        pydantic.Field(alias="maximumSignificantDigits"),
    ] = None
    offset_x: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="offsetX"), pydantic.Field(alias="offsetX")
    ] = None
    offset_y: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="offsetY"), pydantic.Field(alias="offsetY")
    ] = None
    type: typing.Optional[Type] = None
    floating: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
