

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .knowledge_answers_intent_query_shopping_ids import KnowledgeAnswersIntentQueryShoppingIds


class KnowledgeAnswersIntentQueryImpliedEntity(UniversalBaseModel):
    """
    Signals for $QRefImpliedEntities that are merged into entity arguments during parsing.
    """

    annotated_span: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="annotatedSpan"),
        pydantic.Field(
            alias="annotatedSpan",
            description="A copy of the span of canonical (raw) parser input text corresponding to this annotation. Copied from QRefAnnotation.annotated_span.",
        ),
    ] = None
    """
    A copy of the span of canonical (raw) parser input text corresponding to this annotation. Copied from QRefAnnotation.annotated_span.
    """

    eval_data: typing_extensions.Annotated[
        typing.Optional["NlpSemanticParsingAnnotationEvalData"],
        FieldMetadata(alias="evalData"),
        pydantic.Field(alias="evalData", description="This field is used inside Aqua for evaluation purposes."),
    ] = None
    """
    This field is used inside Aqua for evaluation purposes.
    """

    is_ungrounded_value: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isUngroundedValue"),
        pydantic.Field(
            alias="isUngroundedValue",
            description="TODO (b/143536264): Create a new ImpliedTokens message and remove this. Whether the implied entity is ungrounded value, set to true when the entity doesn't have a KG mid.",
        ),
    ] = None
    """
    TODO (b/143536264): Create a new ImpliedTokens message and remove this. Whether the implied entity is ungrounded value, set to true when the entity doesn't have a KG mid.
    """

    mid: typing.Optional[str] = pydantic.Field(default=None)
    """
    The KG mid of the implied entity.
    """

    qref_confidence_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="qrefConfidenceScore"),
        pydantic.Field(
            alias="qrefConfidenceScore",
            description="The QRef confidence (in [0, 1]) of the entity being correctly annotated.",
        ),
    ] = None
    """
    The QRef confidence (in [0, 1]) of the entity being correctly annotated.
    """

    shopping_ids: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryShoppingIds],
        FieldMetadata(alias="shoppingIds"),
        pydantic.Field(
            alias="shoppingIds",
            description="All ShoppingIds for this implied entity that need to be copied to IntentQuery (FunctionCall) if this implied entity is used in intent generation. See go/iql-shopping-ids for details.",
        ),
    ] = None
    """
    All ShoppingIds for this implied entity that need to be copied to IntentQuery (FunctionCall) if this implied entity is used in intent generation. See go/iql-shopping-ids for details.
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
    KnowledgeAnswersIntentQueryImpliedEntity, NlpSemanticParsingAnnotationEvalData=NlpSemanticParsingAnnotationEvalData
)
