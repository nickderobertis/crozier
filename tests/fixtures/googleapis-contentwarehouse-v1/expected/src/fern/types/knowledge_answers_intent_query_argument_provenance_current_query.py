

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .knowledge_answers_intent_query_argument_provenance_neural_location_annotator import (
    KnowledgeAnswersIntentQueryArgumentProvenanceNeuralLocationAnnotator,
)


class KnowledgeAnswersIntentQueryArgumentProvenanceCurrentQuery(UniversalBaseModel):
    """
    NOTE: These comments should stay in sync with the comments in logs/proto/knowledge/interpretation/intent_query.proto LINT.IfChange The argument comes from the current query. For example: U: Book a hotel in Paris. [BookHotel(location=/m/paris)] The "location" argument would have a provenance of CURRENT_QUERY.
    """

    eval_data: typing_extensions.Annotated[
        typing.Optional[typing.List["NlpSemanticParsingAnnotationEvalData"]],
        FieldMetadata(alias="evalData"),
        pydantic.Field(
            alias="evalData",
            description="The span(s) in the query where the value comes from. Note that if the argument is split across the current and previous query, this message should *NOT* be populated. Please use PreviousQuery below, populating it's eval-data fields accordingly.",
        ),
    ] = None
    """
    The span(s) in the query where the value comes from. Note that if the argument is split across the current and previous query, this message should *NOT* be populated. Please use PreviousQuery below, populating it's eval-data fields accordingly.
    """

    neural_location_annotator: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryArgumentProvenanceNeuralLocationAnnotator],
        FieldMetadata(alias="neuralLocationAnnotator"),
        pydantic.Field(alias="neuralLocationAnnotator"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .nlp_semantic_parsing_annotation_eval_data import NlpSemanticParsingAnnotationEvalData

update_forward_refs(
    KnowledgeAnswersIntentQueryArgumentProvenanceCurrentQuery,
    NlpSemanticParsingAnnotationEvalData=NlpSemanticParsingAnnotationEvalData,
)
