

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .conversion_result_converted_type import ConversionResultConvertedType
from .conversion_result_original_type import ConversionResultOriginalType


class ConversionResult(UniversalBaseModel):
    original_value: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="originalValue"), pydantic.Field(alias="originalValue")
    ] = None
    original_type: typing_extensions.Annotated[
        typing.Optional[ConversionResultOriginalType],
        FieldMetadata(alias="originalType"),
        pydantic.Field(alias="originalType"),
    ] = None
    converted_value: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="convertedValue"), pydantic.Field(alias="convertedValue")
    ] = None
    converted_type: typing_extensions.Annotated[
        typing.Optional[ConversionResultConvertedType],
        FieldMetadata(alias="convertedType"),
        pydantic.Field(alias="convertedType"),
    ] = None
    percentage: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
