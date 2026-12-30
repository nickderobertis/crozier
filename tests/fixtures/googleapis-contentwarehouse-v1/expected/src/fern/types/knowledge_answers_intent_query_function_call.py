

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .knowledge_answers_intent_modifiers import KnowledgeAnswersIntentModifiers
from .knowledge_answers_intent_query_concept_info import KnowledgeAnswersIntentQueryConceptInfo
from .knowledge_answers_intent_query_tokens import KnowledgeAnswersIntentQueryTokens
from .knowledge_answers_marker import KnowledgeAnswersMarker
from .knowledge_answers_meaning_schema_key import KnowledgeAnswersMeaningSchemaKey
from .knowledge_answers_sensitivity_sensitivity import KnowledgeAnswersSensitivitySensitivity
from .nlp_meaning_meaning_remodeling_control import NlpMeaningMeaningRemodelingControl


class KnowledgeAnswersIntentQueryFunctionCall(UniversalBaseModel):
    """
    A message representing the function call of an answers intent query. Next ID: 21 Important: If you add new fields that do not reflect signals data, but actual semantics of the FunctionCall, please also update CreateFuncallCopyWithoutSignals and CreateFuncallCopyWithArgumentSignals in function_call_utils. LINT.IfChange
    """

    argument: typing.Optional[typing.List["KnowledgeAnswersIntentQueryArgument"]] = pydantic.Field(default=None)
    """
    A list of arguments of this function call.
    """

    catalog_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="catalogVersion"),
        pydantic.Field(
            alias="catalogVersion",
            description="The corresponding meaning catalog version that was used to generate this FunctionCall.",
        ),
    ] = None
    """
    The corresponding meaning catalog version that was used to generate this FunctionCall.
    """

    concept_info: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryConceptInfo],
        FieldMetadata(alias="conceptInfo"),
        pydantic.Field(
            alias="conceptInfo",
            description="Information about the corresponding Concept for this MRF Expression. For more details see go/concepts-roofshot.",
        ),
    ] = None
    """
    Information about the corresponding Concept for this MRF Expression. For more details see go/concepts-roofshot.
    """

    contextual_sensitivity: typing_extensions.Annotated[
        typing.Optional[typing.List[KnowledgeAnswersSensitivitySensitivity]],
        FieldMetadata(alias="contextualSensitivity"),
        pydantic.Field(
            alias="contextualSensitivity",
            description="Contextual Sensitivity (go/contextual-sensitivity) metadata indicating that a policy- or privacy- sensitive conversation context (previous queries, rewritten user queries, and previous system responses, like attentional entities) is used to generate this FunctionCall. This needs propagation (1) from Interp to DialogIntentState (DIS) (see b/148479837) and (2) from QRewrite/QUS down to Assistant Server's memory finalizer. One can use knowledge/answers/sensitivity/sensitivity_reader.h to parse this proto. NOTE(b/149091449): This is part of the migration of contextual sensitivity protos from Interp sensitivity extension. (nlp::semantic_parsing::sensitivity) to this proto field. See the bug to track the migration progress and for more details.",
        ),
    ] = None
    """
    Contextual Sensitivity (go/contextual-sensitivity) metadata indicating that a policy- or privacy- sensitive conversation context (previous queries, rewritten user queries, and previous system responses, like attentional entities) is used to generate this FunctionCall. This needs propagation (1) from Interp to DialogIntentState (DIS) (see b/148479837) and (2) from QRewrite/QUS down to Assistant Server's memory finalizer. One can use knowledge/answers/sensitivity/sensitivity_reader.h to parse this proto. NOTE(b/149091449): This is part of the migration of contextual sensitivity protos from Interp sensitivity extension. (nlp::semantic_parsing::sensitivity) to this proto field. See the bug to track the migration progress and for more details.
    """

    enabled_remodelings: typing_extensions.Annotated[
        typing.Optional[NlpMeaningMeaningRemodelingControl],
        FieldMetadata(alias="enabledRemodelings"),
        pydantic.Field(
            alias="enabledRemodelings",
            description="Contains data about which remodelings are being used for this funcall. For more information see go/meaning-remodeling-framework.",
        ),
    ] = None
    """
    Contains data about which remodelings are being used for this funcall. For more information see go/meaning-remodeling-framework.
    """

    ignored_tokens: typing_extensions.Annotated[
        typing.Optional[typing.List[KnowledgeAnswersIntentQueryTokens]],
        FieldMetadata(alias="ignoredTokens"),
        pydantic.Field(
            alias="ignoredTokens",
            description='A list of token lists that were ignored during parsing because they are known context phrases for this interpretation. For example, for query [tell me how tall height of Obama really], assuming "tell me", "tall", "of", "really" are explained and thus ignored, with corresponding prior 0.9, 0.8, 0.7, 0.6, following ignored tokens will be populated: { ignored_tokens { token { ngram: "tell me", prior: 0.9} score: 0.9 } ignored_tokens { token { ngram: "tall", prior: 0.8} token { ngram: "of", prior: 0.7} score: 0.56 // currently score = prior1 * prior2 * ... * prior N } ignored_tokens { token { ngram: "really", prior: 0.6} score: 0.6 } } These tokens can serve two purpose: 1) debug info to show why an interpretation is generated; 2) carry the signals for downstream usage. Note: This field is under active development, and significant changes could happen. Please contact porky-pig@ if you want to use it.',
        ),
    ] = None
    """
    A list of token lists that were ignored during parsing because they are known context phrases for this interpretation. For example, for query [tell me how tall height of Obama really], assuming "tell me", "tall", "of", "really" are explained and thus ignored, with corresponding prior 0.9, 0.8, 0.7, 0.6, following ignored tokens will be populated: { ignored_tokens { token { ngram: "tell me", prior: 0.9} score: 0.9 } ignored_tokens { token { ngram: "tall", prior: 0.8} token { ngram: "of", prior: 0.7} score: 0.56 // currently score = prior1 * prior2 * ... * prior N } ignored_tokens { token { ngram: "really", prior: 0.6} score: 0.6 } } These tokens can serve two purpose: 1) debug info to show why an interpretation is generated; 2) carry the signals for downstream usage. Note: This field is under active development, and significant changes could happen. Please contact porky-pig@ if you want to use it.
    """

    key: typing.Optional[KnowledgeAnswersMeaningSchemaKey] = pydantic.Field(default=None)
    """
    The primary key for this FunctionCall. Note: This is still under development and not available for general use. Contact meaning-platform-eng@ for questions.
    """

    marker: typing.Optional[KnowledgeAnswersMarker] = pydantic.Field(default=None)
    """
    The marker specifies the purpose of this meaning struct / function call: Is it asking a question, and if yes, for which slot(s)? Is it a command, statement, etc? This corresponds to a (very coarse) notion of dialog acts. In the absence of this field, it will be inferred using the following algorithm (subject to marker applicability rules specified in marker.proto, see also go/requested-slots): 1) Use the underlying Meaning Schema's default marker, if applicable. 2) Assume that the Meaning Struct is polar or a statement. The presence of a marker will affect the value type of this function call.
    """

    modifiers: typing.Optional[KnowledgeAnswersIntentModifiers] = pydantic.Field(default=None)
    """
    A flattened representation of all intent modifiers that apply to this function call.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of this function call. The name must be present. If it is omitted, the FunctionCall is not well-formed.
    """

    sensitivity: typing.Optional[KnowledgeAnswersSensitivitySensitivity] = pydantic.Field(default=None)
    """
    Intent level query sensitivity (go/sensitive-intents). This metadata comes directly from Intent Catalog, indicating a single-shot query sensitivity without putting context into considerations. Therefore, this requires a one-to-one match with each intent registered in Intent Catalog.
    """

    signals: typing.Optional["KnowledgeAnswersIntentQueryFunctionCallSignals"] = pydantic.Field(default=None)
    """
    Signals at the function call level
    """

    unexplained_tokens: typing_extensions.Annotated[
        typing.Optional[typing.List[KnowledgeAnswersIntentQueryTokens]],
        FieldMetadata(alias="unexplainedTokens"),
        pydantic.Field(
            alias="unexplainedTokens",
            description="A list of tokens that were ignored during parsing that cannot be explained by context phrases.",
        ),
    ] = None
    """
    A list of tokens that were ignored during parsing that cannot be explained by context phrases.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .knowledge_answers_intent_query_argument import KnowledgeAnswersIntentQueryArgument
from .knowledge_answers_intent_query_argument_value import KnowledgeAnswersIntentQueryArgumentValue
from .knowledge_answers_intent_query_function_call_signals import KnowledgeAnswersIntentQueryFunctionCallSignals
from .knowledge_answers_intent_query_sensitive_argument_value_guard import (
    KnowledgeAnswersIntentQuerySensitiveArgumentValueGuard,
)

update_forward_refs(
    KnowledgeAnswersIntentQueryFunctionCall,
    KnowledgeAnswersIntentQueryArgument=KnowledgeAnswersIntentQueryArgument,
    KnowledgeAnswersIntentQueryArgumentValue=KnowledgeAnswersIntentQueryArgumentValue,
    KnowledgeAnswersIntentQueryFunctionCallSignals=KnowledgeAnswersIntentQueryFunctionCallSignals,
    KnowledgeAnswersIntentQuerySensitiveArgumentValueGuard=KnowledgeAnswersIntentQuerySensitiveArgumentValueGuard,
)
