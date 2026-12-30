

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .assistant_prefulfillment_ranker_prefulfillment_signals import AssistantPrefulfillmentRankerPrefulfillmentSignals
from .knowledge_answers_dialog_referential_resolution import KnowledgeAnswersDialogReferentialResolution
from .knowledge_answers_intent_query_argument_provenance import KnowledgeAnswersIntentQueryArgumentProvenance
from .knowledge_answers_intent_query_attribute_signal import KnowledgeAnswersIntentQueryAttributeSignal
from .knowledge_answers_intent_query_concept_signals import KnowledgeAnswersIntentQueryConceptSignals
from .knowledge_answers_intent_query_function_call_signals_confidence_level import (
    KnowledgeAnswersIntentQueryFunctionCallSignalsConfidenceLevel,
)
from .knowledge_answers_intent_query_function_call_signals_freefolks_trigger import (
    KnowledgeAnswersIntentQueryFunctionCallSignalsFreefolksTrigger,
)
from .knowledge_answers_intent_query_function_call_signals_intent_annotation_sources_item import (
    KnowledgeAnswersIntentQueryFunctionCallSignalsIntentAnnotationSourcesItem,
)
from .knowledge_answers_intent_query_function_call_signals_role import (
    KnowledgeAnswersIntentQueryFunctionCallSignalsRole,
)
from .knowledge_answers_intent_query_grounding_signals import KnowledgeAnswersIntentQueryGroundingSignals
from .knowledge_answers_intent_query_local_signals import KnowledgeAnswersIntentQueryLocalSignals
from .knowledge_answers_intent_query_parsing_signals import KnowledgeAnswersIntentQueryParsingSignals
from .knowledge_answers_intent_query_response_meaning_signals_response_meaning_signals import (
    KnowledgeAnswersIntentQueryResponseMeaningSignalsResponseMeaningSignals,
)
from .knowledge_answers_intent_query_shopping_ids import KnowledgeAnswersIntentQueryShoppingIds
from .knowledge_answers_intent_query_signal_computation_fallback_intent import (
    KnowledgeAnswersIntentQuerySignalComputationFallbackIntent,
)
from .nlp_semantic_parsing_expression_status import NlpSemanticParsingExpressionStatus
from .universalsearch_new_packer_knowledge_result_support import UniversalsearchNewPackerKnowledgeResultSupport


class KnowledgeAnswersIntentQueryFunctionCallSignals(UniversalBaseModel):
    """
    Next ID: 39
    """

    argument_composing_mid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="argumentComposingMid"),
        pydantic.Field(
            alias="argumentComposingMid",
            description="The argument mid that was used to compose the entity for a concept interpretation, along with the intent_composing_mid (one of the intent's equivalent MIDs).",
        ),
    ] = None
    """
    The argument mid that was used to compose the entity for a concept interpretation, along with the intent_composing_mid (one of the intent's equivalent MIDs).
    """

    attribute_signals: typing_extensions.Annotated[
        typing.Optional[typing.List[KnowledgeAnswersIntentQueryAttributeSignal]],
        FieldMetadata(alias="attributeSignals"),
        pydantic.Field(
            alias="attributeSignals",
            description="The attributes from which this intent was generated during execution of AttributeSignalsProvider. |attribute_signals| is only populated for single entity funcalls.",
        ),
    ] = None
    """
    The attributes from which this intent was generated during execution of AttributeSignalsProvider. |attribute_signals| is only populated for single entity funcalls.
    """

    concept_entity_mid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="conceptEntityMid"),
        pydantic.Field(
            alias="conceptEntityMid",
            description="An entity that represents the concept of an entity-attribute intent by being composed of an intent equivalent MID and the argument MID.",
        ),
    ] = None
    """
    An entity that represents the concept of an entity-attribute intent by being composed of an intent equivalent MID and the argument MID.
    """

    concept_signals: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryConceptSignals],
        FieldMetadata(alias="conceptSignals"),
        pydantic.Field(
            alias="conceptSignals",
            description="Information about the corresponding Concept attached to the FunctionCall. go/concept-roofshot.",
        ),
    ] = None
    """
    Information about the corresponding Concept attached to the FunctionCall. go/concept-roofshot.
    """

    confidence_level: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryFunctionCallSignalsConfidenceLevel],
        FieldMetadata(alias="confidenceLevel"),
        pydantic.Field(alias="confidenceLevel"),
    ] = None
    deduped_funcalls: typing_extensions.Annotated[
        typing.Optional[typing.List["KnowledgeAnswersIntentQueryFunctionCall"]],
        FieldMetadata(alias="dedupedFuncalls"),
        pydantic.Field(alias="dedupedFuncalls", description="FunctionCall-s that this funcall was deduped against."),
    ] = None
    """
    FunctionCall-s that this funcall was deduped against.
    """

    expression_status: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingExpressionStatus],
        FieldMetadata(alias="expressionStatus"),
        pydantic.Field(
            alias="expressionStatus",
            description="Status indicating whether the user has completely expressed their intended semantics. (See go/streaming-nlu-fulfilment-protocol-v1 for more info. )",
        ),
    ] = None
    """
    Status indicating whether the user has completely expressed their intended semantics. (See go/streaming-nlu-fulfilment-protocol-v1 for more info. )
    """

    freefolks_trigger: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryFunctionCallSignalsFreefolksTrigger],
        FieldMetadata(alias="freefolksTrigger"),
        pydantic.Field(alias="freefolksTrigger"),
    ] = None
    grounding_signals: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryGroundingSignals],
        FieldMetadata(alias="groundingSignals"),
        pydantic.Field(
            alias="groundingSignals",
            description="Grounding signals for ranking/filtering, as well as whether to use Grounding Box and PGRP in AnswersRewriter. See comment on GroundingSignals for details.",
        ),
    ] = None
    """
    Grounding signals for ranking/filtering, as well as whether to use Grounding Box and PGRP in AnswersRewriter. See comment on GroundingSignals for details.
    """

    high_confidence: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="highConfidence"),
        pydantic.Field(
            alias="highConfidence",
            description="Used to indicate that an interpretation is high confidence and triggers different voting behavior. This bit should only be set for verticals. DEPRECATED. Use confidence_level instead.",
        ),
    ] = None
    """
    Used to indicate that an interpretation is high confidence and triggers different voting behavior. This bit should only be set for verticals. DEPRECATED. Use confidence_level instead.
    """

    intent_annotation_sources: typing_extensions.Annotated[
        typing.Optional[typing.List[KnowledgeAnswersIntentQueryFunctionCallSignalsIntentAnnotationSourcesItem]],
        FieldMetadata(alias="intentAnnotationSources"),
        pydantic.Field(alias="intentAnnotationSources"),
    ] = None
    intent_composing_mid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="intentComposingMid"),
        pydantic.Field(
            alias="intentComposingMid",
            description="An intent_relevant_mid that was used to compose the entity for a concept interpretation, along with argument_composing_mid (the question's argument MID).",
        ),
    ] = None
    """
    An intent_relevant_mid that was used to compose the entity for a concept interpretation, along with argument_composing_mid (the question's argument MID).
    """

    intent_provenance: typing_extensions.Annotated[
        typing.Optional[typing.List[KnowledgeAnswersIntentQueryArgumentProvenance]],
        FieldMetadata(alias="intentProvenance"),
        pydantic.Field(
            alias="intentProvenance",
            description="Information about where the value of this intent came from. For example, it could have been explicitly provided in the query, pulled in from the previous dialog state, or pulled from previous queries.",
        ),
    ] = None
    """
    Information about where the value of this intent came from. For example, it could have been explicitly provided in the query, pulled in from the previous dialog state, or pulled from previous queries.
    """

    intent_relevant_mid: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="intentRelevantMid"),
        pydantic.Field(
            alias="intentRelevantMid",
            description="KG mids of entities that represent this intent. These entities are seen as equivalent to the Intent definition, and are specified in the Intent Catalog as relevant_mid.",
        ),
    ] = None
    """
    KG mids of entities that represent this intent. These entities are seen as equivalent to the Intent definition, and are specified in the Intent Catalog as relevant_mid.
    """

    is_close_interpretation: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isCloseInterpretation"),
        pydantic.Field(
            alias="isCloseInterpretation",
            description="Whether the interpretation was generated using similar queries in POSTREF. In case POSTREF_AQUA generated the same entity-attribute interpretation, this is still set to true.",
        ),
    ] = None
    """
    Whether the interpretation was generated using similar queries in POSTREF. In case POSTREF_AQUA generated the same entity-attribute interpretation, this is still set to true.
    """

    is_disambiguation_card_intent: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isDisambiguationCardIntent"),
        pydantic.Field(
            alias="isDisambiguationCardIntent",
            description="Denotes whether this is an intent being fulfilled from user tapping a disambiguation card. More info in go/cardea-deck.",
        ),
    ] = None
    """
    Denotes whether this is an intent being fulfilled from user tapping a disambiguation card. More info in go/cardea-deck.
    """

    is_disambiguation_intent: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isDisambiguationIntent"),
        pydantic.Field(
            alias="isDisambiguationIntent",
            description="Denotes whether this is a sub-intent of an ambiguous SystemUncertain intent go/intent-disambiguation.",
        ),
    ] = None
    """
    Denotes whether this is a sub-intent of an ambiguous SystemUncertain intent go/intent-disambiguation.
    """

    is_neural_categorical_interpretation: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isNeuralCategoricalInterpretation"),
        pydantic.Field(
            alias="isNeuralCategoricalInterpretation",
            description="Whether the interpretation was generated from the neural categorical parser.",
        ),
    ] = None
    """
    Whether the interpretation was generated from the neural categorical parser.
    """

    is_refined_meaning: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isRefinedMeaning"),
        pydantic.Field(
            alias="isRefinedMeaning",
            description="Whether the FunctionCall is created as a refined_meaning in resolution. Downstream code will look at this field to see if it needs to create a new refined QueryInterpretation.",
        ),
    ] = None
    """
    Whether the FunctionCall is created as a refined_meaning in resolution. Downstream code will look at this field to see if it needs to create a new refined QueryInterpretation.
    """

    is_ui_composition_intent: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isUiCompositionIntent"),
        pydantic.Field(
            alias="isUiCompositionIntent",
            description="Denotes this is a sub-intent used for composing an Assistant UI response. The assistant dialog should output ui_composition_shelf in the SystemResponse if it can fulfill the intent. More info in go/davinci-design and go/davinci-di-fulfillment",
        ),
    ] = None
    """
    Denotes this is a sub-intent used for composing an Assistant UI response. The assistant dialog should output ui_composition_shelf in the SystemResponse if it can fulfill the intent. More info in go/davinci-design and go/davinci-di-fulfillment
    """

    local_signals: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryLocalSignals],
        FieldMetadata(alias="localSignals"),
        pydantic.Field(
            alias="localSignals",
            description="Information about Local results to be used in the Packer for Local Categorical derived intent deduplication and conformance.",
        ),
    ] = None
    """
    Information about Local results to be used in the Packer for Local Categorical derived intent deduplication and conformance.
    """

    osrp_journey_tag: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="osrpJourneyTag"),
        pydantic.Field(
            alias="osrpJourneyTag",
            description="A tag to annotate user's journey (e.g., JourneyFollowCampusUpdates). This will be used for Journey OSRP demo (go/josrp-sprint). !!NOTE!! This field is reserved for Journey OSRP demo, and will be deprecated shortly after its completion. DO NOT USE.",
        ),
    ] = None
    """
    A tag to annotate user's journey (e.g., JourneyFollowCampusUpdates). This will be used for Journey OSRP demo (go/josrp-sprint). !!NOTE!! This field is reserved for Journey OSRP demo, and will be deprecated shortly after its completion. DO NOT USE.
    """

    parsed_due_to_experiment: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="parsedDueToExperiment"),
        pydantic.Field(
            alias="parsedDueToExperiment",
            description="Experiments that caused this FunctionCall to parse, without which this would not have parsed.",
        ),
    ] = None
    """
    Experiments that caused this FunctionCall to parse, without which this would not have parsed.
    """

    parsing_signals: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryParsingSignals],
        FieldMetadata(alias="parsingSignals"),
        pydantic.Field(alias="parsingSignals", description="Parsing signals for ranking/filtering."),
    ] = None
    """
    Parsing signals for ranking/filtering.
    """

    prefulfillment_ranking_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="prefulfillmentRankingScore"),
        pydantic.Field(
            alias="prefulfillmentRankingScore",
            description="Identifies a score, determined before fulfillment but after grounding. Written by the Prefulfillment Ranker, and used as a signal for ACE Ranking.",
        ),
    ] = None
    """
    Identifies a score, determined before fulfillment but after grounding. Written by the Prefulfillment Ranker, and used as a signal for ACE Ranking.
    """

    prefulfillment_signals: typing_extensions.Annotated[
        typing.Optional[AssistantPrefulfillmentRankerPrefulfillmentSignals],
        FieldMetadata(alias="prefulfillmentSignals"),
        pydantic.Field(
            alias="prefulfillmentSignals", description="All the input signals to the Prefulfillment Ranker."
        ),
    ] = None
    """
    All the input signals to the Prefulfillment Ranker.
    """

    referential_resolution: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersDialogReferentialResolution],
        FieldMetadata(alias="referentialResolution"),
        pydantic.Field(
            alias="referentialResolution",
            description="Describes how this intent was resolved via external data (either elsewhere in the query, or in a previous query).",
        ),
    ] = None
    """
    Describes how this intent was resolved via external data (either elsewhere in the query, or in a previous query).
    """

    refx_summary_node_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="refxSummaryNodeId"),
        pydantic.Field(
            alias="refxSummaryNodeId",
            description="The id of the summary node if this funcall represents an mdvc interpretation",
        ),
    ] = None
    """
    The id of the summary node if this funcall represents an mdvc interpretation
    """

    response_meaning_signals: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryResponseMeaningSignalsResponseMeaningSignals],
        FieldMetadata(alias="responseMeaningSignals"),
        pydantic.Field(
            alias="responseMeaningSignals",
            description="Signal data from SRM generation. Solely used internally. See: go/srm-design.",
        ),
    ] = None
    """
    Signal data from SRM generation. Solely used internally. See: go/srm-design.
    """

    result_support: typing_extensions.Annotated[
        typing.Optional[typing.List[UniversalsearchNewPackerKnowledgeResultSupport]],
        FieldMetadata(alias="resultSupport"),
        pydantic.Field(alias="resultSupport", description="The list of result supports for this FunctionCall."),
    ] = None
    """
    The list of result supports for this FunctionCall.
    """

    role: typing.Optional[KnowledgeAnswersIntentQueryFunctionCallSignalsRole] = None
    selected_by_prefulfillment_ranking: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="selectedByPrefulfillmentRanking"),
        pydantic.Field(
            alias="selectedByPrefulfillmentRanking",
            description="Identifies whether the Prefulfillment Ranker selected this intent for emission. This is needed temporarily while migrating intent emitters from ACE to QUS/PFR. See go/pfr-intent-emitter for more info",
        ),
    ] = None
    """
    Identifies whether the Prefulfillment Ranker selected this intent for emission. This is needed temporarily while migrating intent emitters from ACE to QUS/PFR. See go/pfr-intent-emitter for more info
    """

    shopping_ids: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryShoppingIds],
        FieldMetadata(alias="shoppingIds"),
        pydantic.Field(alias="shoppingIds", description="Equivalent shopping ids for the function call."),
    ] = None
    """
    Equivalent shopping ids for the function call.
    """

    signals_fallback_intents: typing_extensions.Annotated[
        typing.Optional[typing.List[KnowledgeAnswersIntentQuerySignalComputationFallbackIntent]],
        FieldMetadata(alias="signalsFallbackIntents"),
        pydantic.Field(
            alias="signalsFallbackIntents",
            description="Additional intents to be used for intent scoring. This field must only be populated when we cannot find a single unified intent. For example, when we compute signals for a LocalEntities function call, this means we could not find a unified intent to capture all the local results. In this case, we add a fallback intent for each local result (e.g. GeoSchool, GeoRestaurant, and GeoBank if those are the results we show).",
        ),
    ] = None
    """
    Additional intents to be used for intent scoring. This field must only be populated when we cannot find a single unified intent. For example, when we compute signals for a LocalEntities function call, this means we could not find a unified intent to capture all the local results. In this case, we add a fallback intent for each local result (e.g. GeoSchool, GeoRestaurant, and GeoBank if those are the results we show).
    """

    uses_prefulfillment_ranker: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="usesPrefulfillmentRanker"),
        pydantic.Field(
            alias="usesPrefulfillmentRanker",
            description="Identifies whether this intent intends to be scored and pruned by the prefulfillment ranker after intent-generation.",
        ),
    ] = None
    """
    Identifies whether this intent intends to be scored and pruned by the prefulfillment ranker after intent-generation.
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
from .knowledge_answers_intent_query_function_call import KnowledgeAnswersIntentQueryFunctionCall
from .knowledge_answers_intent_query_sensitive_argument_value_guard import (
    KnowledgeAnswersIntentQuerySensitiveArgumentValueGuard,
)

update_forward_refs(
    KnowledgeAnswersIntentQueryFunctionCallSignals,
    KnowledgeAnswersIntentQueryArgument=KnowledgeAnswersIntentQueryArgument,
    KnowledgeAnswersIntentQueryArgumentValue=KnowledgeAnswersIntentQueryArgumentValue,
    KnowledgeAnswersIntentQueryFunctionCall=KnowledgeAnswersIntentQueryFunctionCall,
    KnowledgeAnswersIntentQuerySensitiveArgumentValueGuard=KnowledgeAnswersIntentQuerySensitiveArgumentValueGuard,
)
