

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_number_fraction_number import NlpSemanticParsingNumberFractionNumber
from .nlp_semantic_parsing_number_number_modifier import NlpSemanticParsingNumberNumberModifier
from .nlp_semantic_parsing_number_number_spelled_out_type import NlpSemanticParsingNumberNumberSpelledOutType
from .nlp_semantic_parsing_number_simple_number import NlpSemanticParsingNumberSimpleNumber


class NlpSemanticParsingNumberNumber(UniversalBaseModel):
    """
    Next ID: 9
    """

    eval_data: typing_extensions.Annotated[
        typing.Optional["NlpSemanticParsingAnnotationEvalData"],
        FieldMetadata(alias="evalData"),
        pydantic.Field(
            alias="evalData",
            description="Span info of the annotation - mostly used for evaluation purpose. Note: this data must never be used outside Aqua because it relies on the internal tokenization used in Aqua that could change over time.",
        ),
    ] = None
    """
    Span info of the annotation - mostly used for evaluation purpose. Note: this data must never be used outside Aqua because it relies on the internal tokenization used in Aqua that could change over time.
    """

    fraction_number: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingNumberFractionNumber],
        FieldMetadata(alias="fractionNumber"),
        pydantic.Field(alias="fractionNumber"),
    ] = None
    is_spelled_out: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSpelledOut"),
        pydantic.Field(
            alias="isSpelledOut",
            description="An optional field that holds whether the number_type number is a normalized spelled-out number or not. This field will not be set in cases when this information is not available.",
        ),
    ] = None
    """
    An optional field that holds whether the number_type number is a normalized spelled-out number or not. This field will not be set in cases when this information is not available.
    """

    modifier: typing.Optional[NlpSemanticParsingNumberNumberModifier] = pydantic.Field(default=None)
    """
    NumberModifier is used to capture when the expression is not an absolute number, but a number expression to represent an increase/decrease/comparison. E.g. [10 more percent], [5 less].
    """

    normalized_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="normalizedValue"),
        pydantic.Field(
            alias="normalizedValue",
            description='Contains a normalized string representation of the numeric value that has: * No digit grouping delimiter (e.g. "," in english). * Decimal mark (if present) as "." (dot). For fraction_number, this contains the floating point representation of the fraction. The number of digits after the decimal point is defined in the precision field of fraction_number.proto.',
        ),
    ] = None
    """
    Contains a normalized string representation of the numeric value that has: * No digit grouping delimiter (e.g. "," in english). * Decimal mark (if present) as "." (dot). For fraction_number, this contains the floating point representation of the fraction. The number of digits after the decimal point is defined in the precision field of fraction_number.proto.
    """

    raw_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rawText"),
        pydantic.Field(alias="rawText", description="The raw text of the annotation."),
    ] = None
    """
    The raw text of the annotation.
    """

    simple_number: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingNumberSimpleNumber],
        FieldMetadata(alias="simpleNumber"),
        pydantic.Field(alias="simpleNumber"),
    ] = None
    spelled_out_type: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingNumberNumberSpelledOutType],
        FieldMetadata(alias="spelledOutType"),
        pydantic.Field(
            alias="spelledOutType", description="We expect this field to be set only when is_spelled_out is true."
        ),
    ] = None
    """
    We expect this field to be set only when is_spelled_out is true.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .nlp_semantic_parsing_annotation_eval_data import NlpSemanticParsingAnnotationEvalData

update_forward_refs(
    NlpSemanticParsingNumberNumber, NlpSemanticParsingAnnotationEvalData=NlpSemanticParsingAnnotationEvalData
)
