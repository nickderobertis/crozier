

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_datetime_quantity_modifier import NlpSemanticParsingDatetimeQuantityModifier
from .nlp_semantic_parsing_datetime_quantity_unit import NlpSemanticParsingDatetimeQuantityUnit


class NlpSemanticParsingDatetimeQuantity(UniversalBaseModel):
    modifier: typing.Optional[NlpSemanticParsingDatetimeQuantityModifier] = pydantic.Field(default=None)
    """
    For internal use - DateTime subgrammar users should look at Duration.modifier. = MORE in [3 more days].
    """

    number: typing.Optional[float] = pydantic.Field(default=None)
    """
    = 3 in "3 milliseconds".
    """

    number_span: typing_extensions.Annotated[
        typing.Optional["NlpSemanticParsingAnnotationEvalData"],
        FieldMetadata(alias="numberSpan"),
        pydantic.Field(
            alias="numberSpan",
            description="This field keeps the span info of the number element in a quantity expression, which is useful for downstream components to obtain the number annotations inside a quantity when necessary.",
        ),
    ] = None
    """
    This field keeps the span info of the number element in a quantity expression, which is useful for downstream components to obtain the number annotations inside a quantity when necessary.
    """

    symbolic_quantity: typing_extensions.Annotated[
        typing.Optional[typing.List["NlpSemanticParsingDatetimeQuantity"]],
        FieldMetadata(alias="symbolicQuantity"),
        pydantic.Field(
            alias="symbolicQuantity",
            description='Quantities are typically converted into milliseconds, regardless of the units the user used. Sometimes this loses crucial information, e.g., "5 days" vs "5 nights". When quantities are converted to milliseconds, \'symbolic_quantity\' will contain the sequence of units that the user actually supplied. This can be more than one element in cases like "one minute and 30 seconds". In cases where \'symbolic_quantity\' has more than one element, THERE IS NO GUARANTEED ORDER between elements.',
        ),
    ] = None
    """
    Quantities are typically converted into milliseconds, regardless of the units the user used. Sometimes this loses crucial information, e.g., "5 days" vs "5 nights". When quantities are converted to milliseconds, 'symbolic_quantity' will contain the sequence of units that the user actually supplied. This can be more than one element in cases like "one minute and 30 seconds". In cases where 'symbolic_quantity' has more than one element, THERE IS NO GUARANTEED ORDER between elements.
    """

    unit: typing.Optional[NlpSemanticParsingDatetimeQuantityUnit] = pydantic.Field(default=None)
    """
    = MILLISECOND in "3 milliseconds".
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
    NlpSemanticParsingDatetimeQuantity, NlpSemanticParsingAnnotationEvalData=NlpSemanticParsingAnnotationEvalData
)
