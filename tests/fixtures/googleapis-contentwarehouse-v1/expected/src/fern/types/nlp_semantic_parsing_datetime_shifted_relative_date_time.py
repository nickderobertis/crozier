

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_datetime_shifted_relative_date_time_base_type import (
    NlpSemanticParsingDatetimeShiftedRelativeDateTimeBaseType,
)
from .nlp_semantic_parsing_datetime_shifted_relative_date_time_metadata import (
    NlpSemanticParsingDatetimeShiftedRelativeDateTimeMetadata,
)


class NlpSemanticParsingDatetimeShiftedRelativeDateTime(UniversalBaseModel):
    base: typing.Optional["NlpSemanticParsingDatetimeAbsoluteDateTime"] = pydantic.Field(default=None)
    """
    The base could be an absolute datetime point for example: "March 1", a relative datetime point, for example: "2 days before March 1" or a symbolic base type, for example: CURRENT_DATETIME. This could also be used to combine EXPLICIT_PRONOUN with the actual value of that reference being setup as a datetime point in base or relative_base
    """

    base_type: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingDatetimeShiftedRelativeDateTimeBaseType],
        FieldMetadata(alias="baseType"),
        pydantic.Field(alias="baseType"),
    ] = None
    metadata: typing.Optional[NlpSemanticParsingDatetimeShiftedRelativeDateTimeMetadata] = pydantic.Field(default=None)
    """
    Can be used to tag relative datetime expressions with metadata information in the grammar.
    """

    relative_base: typing_extensions.Annotated[
        typing.Optional["NlpSemanticParsingDatetimeResolutionProperties"],
        FieldMetadata(alias="relativeBase"),
        pydantic.Field(alias="relativeBase"),
    ] = None
    shift_amount: typing_extensions.Annotated[
        typing.Optional["NlpSemanticParsingDatetimeQuantity"],
        FieldMetadata(alias="shiftAmount"),
        pydantic.Field(alias="shiftAmount"),
    ] = None
    shift_past: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="shiftPast"),
        pydantic.Field(
            alias="shiftPast", description="If true, shifting to the past; if false, shifting to the future."
        ),
    ] = None
    """
    If true, shifting to the past; if false, shifting to the future.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .nlp_semantic_parsing_datetime_absolute_date_time import NlpSemanticParsingDatetimeAbsoluteDateTime
from .nlp_semantic_parsing_datetime_date_time import NlpSemanticParsingDatetimeDateTime
from .nlp_semantic_parsing_datetime_date_time_property import NlpSemanticParsingDatetimeDateTimeProperty
from .nlp_semantic_parsing_datetime_fetched_relative_date_time import NlpSemanticParsingDatetimeFetchedRelativeDateTime
from .nlp_semantic_parsing_datetime_range import NlpSemanticParsingDatetimeRange
from .nlp_semantic_parsing_datetime_recurrent import NlpSemanticParsingDatetimeRecurrent
from .nlp_semantic_parsing_datetime_relative_date_time import NlpSemanticParsingDatetimeRelativeDateTime
from .nlp_semantic_parsing_datetime_resolution_properties import NlpSemanticParsingDatetimeResolutionProperties
from .nlp_semantic_parsing_datetime_quantity import NlpSemanticParsingDatetimeQuantity

update_forward_refs(
    NlpSemanticParsingDatetimeShiftedRelativeDateTime,
    NlpSemanticParsingDatetimeAbsoluteDateTime=NlpSemanticParsingDatetimeAbsoluteDateTime,
    NlpSemanticParsingDatetimeDateTime=NlpSemanticParsingDatetimeDateTime,
    NlpSemanticParsingDatetimeDateTimeProperty=NlpSemanticParsingDatetimeDateTimeProperty,
    NlpSemanticParsingDatetimeFetchedRelativeDateTime=NlpSemanticParsingDatetimeFetchedRelativeDateTime,
    NlpSemanticParsingDatetimeQuantity=NlpSemanticParsingDatetimeQuantity,
    NlpSemanticParsingDatetimeRange=NlpSemanticParsingDatetimeRange,
    NlpSemanticParsingDatetimeRecurrent=NlpSemanticParsingDatetimeRecurrent,
    NlpSemanticParsingDatetimeRelativeDateTime=NlpSemanticParsingDatetimeRelativeDateTime,
    NlpSemanticParsingDatetimeResolutionProperties=NlpSemanticParsingDatetimeResolutionProperties,
)
