

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_number_simple_number import NlpSemanticParsingNumberSimpleNumber


class NlpSemanticParsingNumberFractionNumber(UniversalBaseModel):
    denominator: typing.Optional[NlpSemanticParsingNumberSimpleNumber] = None
    numerator: typing.Optional[NlpSemanticParsingNumberSimpleNumber] = pydantic.Field(default=None)
    """
    Fields for fraction numbers
    """

    precision: typing.Optional[int] = pydantic.Field(default=None)
    """
    This field is used to indicate the number of digits after the decimal point in the normalized_value field in number.proto, which contains the floating point representation of the fraction
    """

    whole_number: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingNumberSimpleNumber],
        FieldMetadata(alias="wholeNumber"),
        pydantic.Field(alias="wholeNumber", description="This field is set only for mixed fraction"),
    ] = None
    """
    This field is set only for mixed fraction
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
