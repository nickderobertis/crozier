

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_number_simple_number_decimal_mark import NlpSemanticParsingNumberSimpleNumberDecimalMark
from .nlp_semantic_parsing_number_simple_number_grouping_delimiter import (
    NlpSemanticParsingNumberSimpleNumberGroupingDelimiter,
)
from .nlp_semantic_parsing_number_simple_number_grouping_system import (
    NlpSemanticParsingNumberSimpleNumberGroupingSystem,
)
from .nlp_semantic_parsing_number_simple_number_type import NlpSemanticParsingNumberSimpleNumberType


class NlpSemanticParsingNumberSimpleNumber(UniversalBaseModel):
    """
    Next ID: 8
    """

    decimal_mark: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingNumberSimpleNumberDecimalMark],
        FieldMetadata(alias="decimalMark"),
        pydantic.Field(
            alias="decimalMark",
            description="The type of decimal mark that was present before normalization. Note: different locales may use different decimal marks.",
        ),
    ] = None
    """
    The type of decimal mark that was present before normalization. Note: different locales may use different decimal marks.
    """

    grouping_delimiter: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingNumberSimpleNumberGroupingDelimiter],
        FieldMetadata(alias="groupingDelimiter"),
        pydantic.Field(
            alias="groupingDelimiter",
            description="The type of digit grouping delimiter that was present before normalization. Note: different locales may use different digit grouping delimiters.",
        ),
    ] = None
    """
    The type of digit grouping delimiter that was present before normalization. Note: different locales may use different digit grouping delimiters.
    """

    grouping_system: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingNumberSimpleNumberGroupingSystem],
        FieldMetadata(alias="groupingSystem"),
        pydantic.Field(
            alias="groupingSystem", description="We expect this field to be set only when grouping_delimiter is set."
        ),
    ] = None
    """
    We expect this field to be set only when grouping_delimiter is set.
    """

    normalized_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="normalizedValue"),
        pydantic.Field(
            alias="normalizedValue",
            description='Contains a normalized string representation of the numeric value that has: * No digit grouping delimiter (e.g. "," in english). * Decimal mark (if present) as "." (dot). This field is kept for backward compatibility. The field is also available in number.proto',
        ),
    ] = None
    """
    Contains a normalized string representation of the numeric value that has: * No digit grouping delimiter (e.g. "," in english). * Decimal mark (if present) as "." (dot). This field is kept for backward compatibility. The field is also available in number.proto
    """

    prefix: typing.Optional[str] = pydantic.Field(default=None)
    """
    Stores prefix output by the GRM number grammar (http://b/28623478).
    """

    suffix: typing.Optional[str] = pydantic.Field(default=None)
    """
    Stores suffix output
    """

    type: typing.Optional[NlpSemanticParsingNumberSimpleNumberType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
