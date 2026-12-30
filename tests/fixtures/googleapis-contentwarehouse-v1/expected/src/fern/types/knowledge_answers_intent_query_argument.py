

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .knowledge_answers_intent_modifiers import KnowledgeAnswersIntentModifiers
from .knowledge_answers_intent_query_argument_signals import KnowledgeAnswersIntentQueryArgumentSignals
from .knowledge_answers_meaning_schema_slot_key import KnowledgeAnswersMeaningSchemaSlotKey


class KnowledgeAnswersIntentQueryArgument(UniversalBaseModel):
    """
    A message representing the function argument. Next ID: 9 Important: If you add new fields that do not reflect signals data, but actual semantics of the FunctionCall, please also update CreateFuncallCopyWithoutSignals and CreateFuncallCopyWithArgumentSignals in function_call_utils. LINT.IfChange
    """

    eval_data: typing_extensions.Annotated[
        typing.Optional["NlpSemanticParsingAnnotationEvalData"],
        FieldMetadata(alias="evalData"),
        pydantic.Field(
            alias="evalData",
            description="This field is used inside Aqua and outside Aqua for identifying the token indices and/or byte offsets of this argument",
        ),
    ] = None
    """
    This field is used inside Aqua and outside Aqua for identifying the token indices and/or byte offsets of this argument
    """

    heuristic_eval_data: typing_extensions.Annotated[
        typing.Optional["NlpSemanticParsingAnnotationEvalData"],
        FieldMetadata(alias="heuristicEvalData"),
        pydantic.Field(
            alias="heuristicEvalData",
            description="Eval_data was not derived at parsing time (i.e. is not expected to be produced by the IG), but heuristically determined by matching the ArgumentValue to an annotation/query fragment.",
        ),
    ] = None
    """
    Eval_data was not derived at parsing time (i.e. is not expected to be produced by the IG), but heuristically determined by matching the ArgumentValue to an annotation/query fragment.
    """

    key: typing.Optional[KnowledgeAnswersMeaningSchemaSlotKey] = pydantic.Field(default=None)
    """
    Slot schema key for this Argument. Note: This is still under development and not available for general use. Contact meaning-platform-eng@ for questions. Note: Currently MeaningSchemaSlotKey proto has both mid and unique_id. In future, only mid will be present in it. We are in the process of moving "unique_id" out of it. See (b/168907943). Note: The logged version of intent_query will only have "mid" populated in it to save space and avoid data duplication.
    """

    modifiers: typing.Optional[KnowledgeAnswersIntentModifiers] = pydantic.Field(default=None)
    """
    A flattened representation of all intent modifiers that apply to this argument.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of this argument. If this Argument is part of a FunctionCall, it must have a name or it is not well-formed. If this Argument is from an Annotator, the name field should be empty.
    """

    signals: typing.Optional[KnowledgeAnswersIntentQueryArgumentSignals] = pydantic.Field(default=None)
    """
    Signals associated with this argument.
    """

    value: typing.Optional["KnowledgeAnswersIntentQueryArgumentValue"] = pydantic.Field(default=None)
    """
    The value of this argument.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .nlp_semantic_parsing_annotation_eval_data import NlpSemanticParsingAnnotationEvalData
from .knowledge_answers_intent_query_argument_value import KnowledgeAnswersIntentQueryArgumentValue
from .knowledge_answers_intent_query_function_call import KnowledgeAnswersIntentQueryFunctionCall
from .knowledge_answers_intent_query_function_call_signals import KnowledgeAnswersIntentQueryFunctionCallSignals
from .knowledge_answers_intent_query_sensitive_argument_value_guard import (
    KnowledgeAnswersIntentQuerySensitiveArgumentValueGuard,
)

update_forward_refs(
    KnowledgeAnswersIntentQueryArgument,
    KnowledgeAnswersIntentQueryArgumentValue=KnowledgeAnswersIntentQueryArgumentValue,
    KnowledgeAnswersIntentQueryFunctionCall=KnowledgeAnswersIntentQueryFunctionCall,
    KnowledgeAnswersIntentQueryFunctionCallSignals=KnowledgeAnswersIntentQueryFunctionCallSignals,
    KnowledgeAnswersIntentQuerySensitiveArgumentValueGuard=KnowledgeAnswersIntentQuerySensitiveArgumentValueGuard,
    NlpSemanticParsingAnnotationEvalData=NlpSemanticParsingAnnotationEvalData,
)
