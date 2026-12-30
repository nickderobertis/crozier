

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class NlpSemanticParsingAnnotationEvalData(UniversalBaseModel):
    """
    Annotators whose semantics are represented via a protocol message should add to that message a field or extension of this type and set it using Annotator::PopulateAnnotationEvalData to enable span-based evaluation metrics in training. Evaluation is done based on token spans. The byte span aligns with the token span and is used when saving examples. Background: In some settings, the examples used to induce/train a grammar do not specify complete semantics of an annotation. For example, some examples that come from Ewok specify only the span associated with each annotation. This message allows evaluation metrics to test the span by embedding it in the semantics. LINT.IfChange
    """

    additional_spans: typing_extensions.Annotated[
        typing.Optional[typing.List["NlpSemanticParsingAnnotationEvalData"]],
        FieldMetadata(alias="additionalSpans"),
        pydantic.Field(
            alias="additionalSpans", description="Additional spans after the first. Empty in all additional_spans."
        ),
    ] = None
    """
    Additional spans after the first. Empty in all additional_spans.
    """

    num_bytes: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="numBytes"), pydantic.Field(alias="numBytes")
    ] = None
    num_tokens: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="numTokens"), pydantic.Field(alias="numTokens")
    ] = None
    start_byte: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="startByte"),
        pydantic.Field(
            alias="startByte",
            description="Byte position within the utterance. Safe to use across different components of the NLU stack as long as said components have access to the same query.",
        ),
    ] = None
    """
    Byte position within the utterance. Safe to use across different components of the NLU stack as long as said components have access to the same query.
    """

    start_token: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="startToken"),
        pydantic.Field(
            alias="startToken",
            description="Token position. This is cleared when normalizing examples for storage because tokenization changes over time. DO NOT use these two fields across components that use different tokenizations.",
        ),
    ] = None
    """
    Token position. This is cleared when normalizing examples for storage because tokenization changes over time. DO NOT use these two fields across components that use different tokenizations.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(NlpSemanticParsingAnnotationEvalData)
