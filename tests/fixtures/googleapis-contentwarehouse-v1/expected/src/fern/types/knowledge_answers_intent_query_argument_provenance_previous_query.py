

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .event_id_message import EventIdMessage
from .knowledge_answers_intent_query_argument_provenance_neural_location_annotator import (
    KnowledgeAnswersIntentQueryArgumentProvenanceNeuralLocationAnnotator,
)
from .knowledge_answers_intent_query_argument_provenance_previous_query_role import (
    KnowledgeAnswersIntentQueryArgumentProvenancePreviousQueryRole,
)
from .knowledge_answers_intent_query_argument_provenance_previous_query_source import (
    KnowledgeAnswersIntentQueryArgumentProvenancePreviousQuerySource,
)


class KnowledgeAnswersIntentQueryArgumentProvenancePreviousQuery(UniversalBaseModel):
    """
    The value is carried over from either the previous winning IntentQuery or an entity annotated by QRef in a previous query. For example: U: How old is Obama. [Age(person=/m/obama)] G: Barack Obama is 56 years old. U: Who is his wife. [Spouse(person=/m/obama)] The "person" argument would have a provenance of PREVIOUS_QUERY. However, if a dialog publishes an attentional entity for "Obama", the "person" argument can have a provenance of ATTENTIONAL_ENTITY instead. This includes arguments with provenance that spans both the current and previous query.
    """

    current_query_eval_data: typing_extensions.Annotated[
        typing.Optional[typing.List["NlpSemanticParsingAnnotationEvalData"]],
        FieldMetadata(alias="currentQueryEvalData"),
        pydantic.Field(
            alias="currentQueryEvalData",
            description="The span(s) in the current query where the value comes from. This is used when the argument spans both the current and previous query. Eg jfk death -> [death, when] spans both queries.",
        ),
    ] = None
    """
    The span(s) in the current query where the value comes from. This is used when the argument spans both the current and previous query. Eg jfk death -> [death, when] spans both queries.
    """

    eval_data: typing_extensions.Annotated[
        typing.Optional[typing.List["NlpSemanticParsingAnnotationEvalData"]],
        FieldMetadata(alias="evalData"),
        pydantic.Field(alias="evalData", description="The span(s) in the query where the value comes from."),
    ] = None
    """
    The span(s) in the query where the value comes from.
    """

    event_id: typing_extensions.Annotated[
        typing.Optional[EventIdMessage],
        FieldMetadata(alias="eventId"),
        pydantic.Field(alias="eventId", description="The event ID of the query where this value was pulled from."),
    ] = None
    """
    The event ID of the query where this value was pulled from.
    """

    neural_location_annotator: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryArgumentProvenanceNeuralLocationAnnotator],
        FieldMetadata(alias="neuralLocationAnnotator"),
        pydantic.Field(alias="neuralLocationAnnotator"),
    ] = None
    role: typing.Optional[KnowledgeAnswersIntentQueryArgumentProvenancePreviousQueryRole] = None
    source: typing.Optional[KnowledgeAnswersIntentQueryArgumentProvenancePreviousQuerySource] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .nlp_semantic_parsing_annotation_eval_data import NlpSemanticParsingAnnotationEvalData

update_forward_refs(
    KnowledgeAnswersIntentQueryArgumentProvenancePreviousQuery,
    NlpSemanticParsingAnnotationEvalData=NlpSemanticParsingAnnotationEvalData,
)
