

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .knowledge_answers_intent_query_argument_provenance_attentional_entity import (
    KnowledgeAnswersIntentQueryArgumentProvenanceAttentionalEntity,
)
from .knowledge_answers_intent_query_argument_provenance_current_query import (
    KnowledgeAnswersIntentQueryArgumentProvenanceCurrentQuery,
)
from .knowledge_answers_intent_query_argument_provenance_injected_contextual_schema import (
    KnowledgeAnswersIntentQueryArgumentProvenanceInjectedContextualSchema,
)
from .knowledge_answers_intent_query_argument_provenance_previous_query import (
    KnowledgeAnswersIntentQueryArgumentProvenancePreviousQuery,
)
from .knowledge_answers_intent_query_argument_provenance_previous_response_meaning import (
    KnowledgeAnswersIntentQueryArgumentProvenancePreviousResponseMeaning,
)
from .knowledge_answers_intent_query_argument_provenance_previous_task_state import (
    KnowledgeAnswersIntentQueryArgumentProvenancePreviousTaskState,
)
from .knowledge_answers_intent_query_argument_provenance_query_anaphor import (
    KnowledgeAnswersIntentQueryArgumentProvenanceQueryAnaphor,
)
from .knowledge_answers_intent_query_argument_provenance_search_answer_value import (
    KnowledgeAnswersIntentQueryArgumentProvenanceSearchAnswerValue,
)


class KnowledgeAnswersIntentQueryArgumentProvenance(UniversalBaseModel):
    """
    NextId: 11
    """

    anaphor: typing.Optional[KnowledgeAnswersIntentQueryArgumentProvenanceQueryAnaphor] = pydantic.Field(default=None)
    """
    If populated, the current query contains an anaphor that refers to the value. For example: U: Weather in Paris. [Weather(location=paris)] G: 65 degrees and sunny. U: How many people live there? [Population(city=paris)] The "there" in the current query would have the "anaphor" field set. NOTE: after a string rewrite this field will not be populated anymore if the rewrite replaced the anaphor with the corresponding value. For example, if we rewrite [How many people there] to [How many people in Paris], the CurrentQuerySignals for "paris" will not contain an "anaphor" message anymore in the following turns. It will only contain an eval_data for the span that corresponds to "paris" in the query.
    """

    attentional_entity: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryArgumentProvenanceAttentionalEntity],
        FieldMetadata(alias="attentionalEntity"),
        pydantic.Field(alias="attentionalEntity"),
    ] = None
    current_query: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryArgumentProvenanceCurrentQuery],
        FieldMetadata(alias="currentQuery"),
        pydantic.Field(
            alias="currentQuery",
            description='NOTE: PreviousQuery is used for values that originate directly from QRef entities annotated in the user query. AttentionalEntity is used for values that come from the system (entities published by a dialog). These values could also originate from an entity annotated by QRef in the query, but this is not necessarily the case. SearchAnswerValue is used for values that come from the system as part of the answer of the user query. For example: U: Wife of Barack Obama G: Barack Obama\'s wife is Michelle Obama Here "Barack Obama" can have an ArgumentProvenance of PreviousQuery, or AttentionalEntity if a dialog publishes that entity and the interpretation pulls the value from it. "Michelle Obama" can have an ArgumentProvenance of SearchAnswerValue, or AttentionalEntity if the dialog publishes that entity and the interpretation pulls the value it.',
        ),
    ] = None
    """
    NOTE: PreviousQuery is used for values that originate directly from QRef entities annotated in the user query. AttentionalEntity is used for values that come from the system (entities published by a dialog). These values could also originate from an entity annotated by QRef in the query, but this is not necessarily the case. SearchAnswerValue is used for values that come from the system as part of the answer of the user query. For example: U: Wife of Barack Obama G: Barack Obama's wife is Michelle Obama Here "Barack Obama" can have an ArgumentProvenance of PreviousQuery, or AttentionalEntity if a dialog publishes that entity and the interpretation pulls the value from it. "Michelle Obama" can have an ArgumentProvenance of SearchAnswerValue, or AttentionalEntity if the dialog publishes that entity and the interpretation pulls the value it.
    """

    injected_contextual_schema: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryArgumentProvenanceInjectedContextualSchema],
        FieldMetadata(alias="injectedContextualSchema"),
        pydantic.Field(alias="injectedContextualSchema"),
    ] = None
    previous_query: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryArgumentProvenancePreviousQuery],
        FieldMetadata(alias="previousQuery"),
        pydantic.Field(alias="previousQuery"),
    ] = None
    previous_response_meaning: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryArgumentProvenancePreviousResponseMeaning],
        FieldMetadata(alias="previousResponseMeaning"),
        pydantic.Field(alias="previousResponseMeaning"),
    ] = None
    previous_task_state: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryArgumentProvenancePreviousTaskState],
        FieldMetadata(alias="previousTaskState"),
        pydantic.Field(alias="previousTaskState"),
    ] = None
    search_answer_value: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryArgumentProvenanceSearchAnswerValue],
        FieldMetadata(alias="searchAnswerValue"),
        pydantic.Field(alias="searchAnswerValue"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(KnowledgeAnswersIntentQueryArgumentProvenance)
