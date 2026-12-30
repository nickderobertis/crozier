

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .knowledge_answers_intent_query_argument_provenance_previous_task_state_list_candidate import (
    KnowledgeAnswersIntentQueryArgumentProvenancePreviousTaskStateListCandidate,
)
from .knowledge_answers_intent_query_argument_provenance_previous_task_state_previous_function_call import (
    KnowledgeAnswersIntentQueryArgumentProvenancePreviousTaskStatePreviousFunctionCall,
)


class KnowledgeAnswersIntentQueryArgumentProvenancePreviousTaskState(UniversalBaseModel):
    """
    Value is derived from previous task state (go/taskstates).
    """

    argument_name: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="argumentName"),
        pydantic.Field(
            alias="argumentName",
            description="Argument names in the DialogIntentState that the argument corresponds to. This is repeated so it can handle complex argument update paths. (ordered from outermost argument to innermost argument)",
        ),
    ] = None
    """
    Argument names in the DialogIntentState that the argument corresponds to. This is repeated so it can handle complex argument update paths. (ordered from outermost argument to innermost argument)
    """

    current_query_eval_data: typing_extensions.Annotated[
        typing.Optional[typing.List["NlpSemanticParsingAnnotationEvalData"]],
        FieldMetadata(alias="currentQueryEvalData"),
        pydantic.Field(
            alias="currentQueryEvalData",
            description="The span(s) in the current query (if any) used to resolve the previous query's DIS. Example: U: Barack Obama G: Do you want his age or his height? U: The first one. G: Age(/m/obama) In this example, the intent is derived from the previous query's DIS, but also needs to be resolved in the current query since the user was presented with multiple options.",
        ),
    ] = None
    """
    The span(s) in the current query (if any) used to resolve the previous query's DIS. Example: U: Barack Obama G: Do you want his age or his height? U: The first one. G: Age(/m/obama) In this example, the intent is derived from the previous query's DIS, but also needs to be resolved in the current query since the user was presented with multiple options.
    """

    dialog_intent_state_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="dialogIntentStateId"),
        pydantic.Field(
            alias="dialogIntentStateId",
            description="The id of the specific DialogIntentState instance that the argument corresponds to.",
        ),
    ] = None
    """
    The id of the specific DialogIntentState instance that the argument corresponds to.
    """

    intent_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="intentName"),
        pydantic.Field(
            alias="intentName", description="Intent name of the DialogIntentState that the argument corresponds to."
        ),
    ] = None
    """
    Intent name of the DialogIntentState that the argument corresponds to.
    """

    list_candidate: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryArgumentProvenancePreviousTaskStateListCandidate],
        FieldMetadata(alias="listCandidate"),
        pydantic.Field(alias="listCandidate"),
    ] = None
    previous_function_call: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryArgumentProvenancePreviousTaskStatePreviousFunctionCall],
        FieldMetadata(alias="previousFunctionCall"),
        pydantic.Field(alias="previousFunctionCall"),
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
    KnowledgeAnswersIntentQueryArgumentProvenancePreviousTaskState,
    NlpSemanticParsingAnnotationEvalData=NlpSemanticParsingAnnotationEvalData,
)
