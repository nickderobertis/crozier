

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_grounding_ranker_grounding_provider_features import AssistantGroundingRankerGroundingProviderFeatures
from .assistant_grounding_ranker_laa_features import AssistantGroundingRankerLaaFeatures
from .assistant_pfr_smart_home_intent_metadata import AssistantPfrSmartHomeIntentMetadata
from .assistant_pfr_tiebreaking_metadata import AssistantPfrTiebreakingMetadata
from .assistant_prefulfillment_ranker_prefulfillment_signals_binding_set_invalid_reason import (
    AssistantPrefulfillmentRankerPrefulfillmentSignalsBindingSetInvalidReason,
)
from .assistant_prefulfillment_ranker_prefulfillment_signals_binding_set_validity import (
    AssistantPrefulfillmentRankerPrefulfillmentSignalsBindingSetValidity,
)
from .assistant_prefulfillment_ranker_prefulfillment_signals_intent_type import (
    AssistantPrefulfillmentRankerPrefulfillmentSignalsIntentType,
)
from .assistant_prefulfillment_ranker_prefulfillment_signals_phase import (
    AssistantPrefulfillmentRankerPrefulfillmentSignalsPhase,
)
from .assistant_prefulfillment_ranker_prefulfillment_signals_ranker_name import (
    AssistantPrefulfillmentRankerPrefulfillmentSignalsRankerName,
)
from .assistant_prefulfillment_ranker_prefulfillment_signals_search_dispatch import (
    AssistantPrefulfillmentRankerPrefulfillmentSignalsSearchDispatch,
)
from .assistant_prefulfillment_ranker_prefulfillment_signals_sub_intent_type import (
    AssistantPrefulfillmentRankerPrefulfillmentSignalsSubIntentType,
)


class AssistantPrefulfillmentRankerPrefulfillmentSignals(UniversalBaseModel):
    """
    Signals to be used by the Prefulfillment Ranker. Derived from the ParsingSignals and GroundingSignals carried by the FunctionCall. LINT.IfChange Next ID: 69
    """

    binding_set_auis: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="bindingSetAuis"),
        pydantic.Field(alias="bindingSetAuis", description="Assistant User Interaction Score for binding set."),
    ] = None
    """
    Assistant User Interaction Score for binding set.
    """

    binding_set_invalid_reason: typing_extensions.Annotated[
        typing.Optional[AssistantPrefulfillmentRankerPrefulfillmentSignalsBindingSetInvalidReason],
        FieldMetadata(alias="bindingSetInvalidReason"),
        pydantic.Field(
            alias="bindingSetInvalidReason",
            description="BindingSet level invalid reason. This is only useful when the bindingset is invalid after running the horizontal check in HGR. More details: go/gb-infeasible.",
        ),
    ] = None
    """
    BindingSet level invalid reason. This is only useful when the bindingset is invalid after running the horizontal check in HGR. More details: go/gb-infeasible.
    """

    binding_set_pauis: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="bindingSetPauis"),
        pydantic.Field(alias="bindingSetPauis", description="Pauis score for the binding set"),
    ] = None
    """
    Pauis score for the binding set
    """

    binding_set_validity: typing_extensions.Annotated[
        typing.Optional[AssistantPrefulfillmentRankerPrefulfillmentSignalsBindingSetValidity],
        FieldMetadata(alias="bindingSetValidity"),
        pydantic.Field(
            alias="bindingSetValidity",
            description="BindingSet level validity. When one of the GPs returns invalid resolution, or the combined bindingset is invalid, this enum will indidate the validity. More details: go/gb-infeasible.",
        ),
    ] = None
    """
    BindingSet level validity. When one of the GPs returns invalid resolution, or the combined bindingset is invalid, this enum will indidate the validity. More details: go/gb-infeasible.
    """

    calibrated_parsing_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="calibratedParsingScore"),
        pydantic.Field(
            alias="calibratedParsingScore",
            description="A parsing score that is independently calibrated by each parser/IG.",
        ),
    ] = None
    """
    A parsing score that is independently calibrated by each parser/IG.
    """

    deep_media_dominant: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="deepMediaDominant"),
        pydantic.Field(
            alias="deepMediaDominant", description="Whether the intent is dominant according to NSP deep-media."
        ),
    ] = None
    """
    Whether the intent is dominant according to NSP deep-media.
    """

    dominant: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Indicates interpretation dominance predicted by KScorer
    """

    effective_arg_span_length: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="effectiveArgSpanLength"),
        pydantic.Field(
            alias="effectiveArgSpanLength",
            description='The total effective length of the spans for the arguments used to construct the parse. May include vertical specific adjustments. Eg: For the query [delete my 7 p.m. alarm called chicken] and intent Delete_alarm(alarm_object=RD(category=AlarmObject( label="chicken", trigger_time_datetime=<< 7 PM >>))), the effective argument span is "7 p.m." + "chicken" (total length of 13).',
        ),
    ] = None
    """
    The total effective length of the spans for the arguments used to construct the parse. May include vertical specific adjustments. Eg: For the query [delete my 7 p.m. alarm called chicken] and intent Delete_alarm(alarm_object=RD(category=AlarmObject( label="chicken", trigger_time_datetime=<< 7 PM >>))), the effective argument span is "7 p.m." + "chicken" (total length of 13).
    """

    fulfillable_dominant_media: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="fulfillableDominantMedia"),
        pydantic.Field(
            alias="fulfillableDominantMedia", description="Whether this is a fulfillable, dominant Media intent."
        ),
    ] = None
    """
    Whether this is a fulfillable, dominant Media intent.
    """

    generated_by_legacy_aqua_domain: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="generatedByLegacyAquaDomain"),
        pydantic.Field(
            alias="generatedByLegacyAquaDomain",
            description="Whether or not the intent was generated by a legacy Aqua domain that PFR should care about.",
        ),
    ] = None
    """
    Whether or not the intent was generated by a legacy Aqua domain that PFR should care about.
    """

    groundability_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="groundabilityScore"),
        pydantic.Field(
            alias="groundabilityScore",
            description="Grounding Signals. Score indicating how grounded the intent is, populated by the Grounding Box.",
        ),
    ] = None
    """
    Grounding Signals. Score indicating how grounded the intent is, populated by the Grounding Box.
    """

    grounding_provider_features: typing_extensions.Annotated[
        typing.Optional[AssistantGroundingRankerGroundingProviderFeatures],
        FieldMetadata(alias="groundingProviderFeatures"),
        pydantic.Field(
            alias="groundingProviderFeatures",
            description="Grounding Provider related ranking features, including general Grounding Provider ranking features(shared among multiple GPs) and specific Grounding Provider ranking features(provided by a specific GP).",
        ),
    ] = None
    """
    Grounding Provider related ranking features, including general Grounding Provider ranking features(shared among multiple GPs) and specific Grounding Provider ranking features(provided by a specific GP).
    """

    has_answer_group: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasAnswerGroup"),
        pydantic.Field(
            alias="hasAnswerGroup",
            description="Whether the interpretation has a Search answer group object, signifying it came from Search resolution.",
        ),
    ] = None
    """
    Whether the interpretation has a Search answer group object, signifying it came from Search resolution.
    """

    in_query_max_effective_arg_span_length: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="inQueryMaxEffectiveArgSpanLength"),
        pydantic.Field(
            alias="inQueryMaxEffectiveArgSpanLength",
            description="This is a cross-intent feature which is calculated by iterating all intent candidates. This feature should be populated in post-IG stage (before GB).",
        ),
    ] = None
    """
    This is a cross-intent feature which is calculated by iterating all intent candidates. This feature should be populated in post-IG stage (before GB).
    """

    intent_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="intentName"),
        pydantic.Field(
            alias="intentName", description="intent_name is used by PFR ensemble model. See go/pfr_ha_launch_doc"
        ),
    ] = None
    """
    intent_name is used by PFR ensemble model. See go/pfr_ha_launch_doc
    """

    intent_name_auis_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="intentNameAuisScore"),
        pydantic.Field(
            alias="intentNameAuisScore",
            description="QUS intent-based ranking signals. Assistant User Interaction Score which is aggregated using intent name.",
        ),
    ] = None
    """
    QUS intent-based ranking signals. Assistant User Interaction Score which is aggregated using intent name.
    """

    intent_name_auis_score_exp: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="intentNameAuisScoreExp"),
        pydantic.Field(
            alias="intentNameAuisScoreExp",
            description="Assistant User Interaction Score which is aggregated using intent name from exp laelaps.",
        ),
    ] = None
    """
    Assistant User Interaction Score which is aggregated using intent name from exp laelaps.
    """

    intent_name_pauis: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="intentNamePauis"),
        pydantic.Field(alias="intentNamePauis", description="Intent level Pauis User Interaction Score."),
    ] = None
    """
    Intent level Pauis User Interaction Score.
    """

    intent_type: typing_extensions.Annotated[
        typing.Optional[AssistantPrefulfillmentRankerPrefulfillmentSignalsIntentType],
        FieldMetadata(alias="intentType"),
        pydantic.Field(
            alias="intentType",
            description='intent_type differentiates between intents that share the top level intent name. For eg: for TV_FALLBACK_SEARCH_INTENT, the top level intent name must be "Find_media" and the media_object argument within it must be of type "Media_unspecified".',
        ),
    ] = None
    """
    intent_type differentiates between intents that share the top level intent name. For eg: for TV_FALLBACK_SEARCH_INTENT, the top level intent name must be "Find_media" and the media_object argument within it must be of type "Media_unspecified".
    """

    is_dummy_intent: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isDummyIntent"), pydantic.Field(alias="isDummyIntent")
    ] = None
    is_feasible: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isFeasible"),
        pydantic.Field(
            alias="isFeasible",
            description="Feasibility of fulfilling the binding set. Eg: For PlayMedia, this is equivalent to playability. More details: go/hgr-feasibility-feature.",
        ),
    ] = None
    """
    Feasibility of fulfilling the binding set. Eg: For PlayMedia, this is equivalent to playability. More details: go/hgr-feasibility-feature.
    """

    is_fully_grounded: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isFullyGrounded"),
        pydantic.Field(alias="isFullyGrounded", description="Whether the intent is fully grounded."),
    ] = None
    """
    Whether the intent is fully grounded.
    """

    is_high_confidence_podcast_intent: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isHighConfidencePodcastIntent"),
        pydantic.Field(
            alias="isHighConfidencePodcastIntent",
            description="Used for PFR manual rule to prefer high confidence podcast intent (e.g. topical, genre) over generic podcast intents.",
        ),
    ] = None
    """
    Used for PFR manual rule to prefer high confidence podcast intent (e.g. topical, genre) over generic podcast intents.
    """

    is_media_control_intent: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isMediaControlIntent"),
        pydantic.Field(alias="isMediaControlIntent", description="Whether the intent is a media control intent."),
    ] = None
    """
    Whether the intent is a media control intent.
    """

    is_nsp_intent: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isNspIntent"),
        pydantic.Field(alias="isNspIntent", description="Whether this interpretation was genearted by NSP."),
    ] = None
    """
    Whether this interpretation was genearted by NSP.
    """

    is_play_generic_music: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isPlayGenericMusic"),
        pydantic.Field(alias="isPlayGenericMusic", description="Whether the intent is a PlayGenericMusic-type intent."),
    ] = None
    """
    Whether the intent is a PlayGenericMusic-type intent.
    """

    is_podcast_generic_intent: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isPodcastGenericIntent"),
        pydantic.Field(
            alias="isPodcastGenericIntent",
            description="Used for PFR manual rule to prefer high confidence podcast intent (e.g. topical, genre) over generic podcast intents.",
        ),
    ] = None
    """
    Used for PFR manual rule to prefer high confidence podcast intent (e.g. topical, genre) over generic podcast intents.
    """

    is_podcast_intent: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isPodcastIntent"),
        pydantic.Field(alias="isPodcastIntent", description="Whether the intent is a podcast intent."),
    ] = None
    """
    Whether the intent is a podcast intent.
    """

    is_sage_disabled_intent: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSageDisabledIntent"),
        pydantic.Field(
            alias="isSageDisabledIntent", description="Whether the intent is an intent marked disabled by the Sage IG."
        ),
    ] = None
    """
    Whether the intent is an intent marked disabled by the Sage IG.
    """

    is_sage_in_nage_intent: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSageInNageIntent"),
        pydantic.Field(
            alias="isSageInNageIntent",
            description="Whether the intent is produced by the Sage IntentGenerator invoked by the NSP intent-generator (thus, Sage-in-NSP-invoking_Sage, or Sage-in-Nage).",
        ),
    ] = None
    """
    Whether the intent is produced by the Sage IntentGenerator invoked by the NSP intent-generator (thus, Sage-in-NSP-invoking_Sage, or Sage-in-Nage).
    """

    is_sage_intent: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSageIntent"),
        pydantic.Field(alias="isSageIntent", description="Whether this intent was generated by Sage."),
    ] = None
    """
    Whether this intent was generated by Sage.
    """

    is_score_based_intent: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isScoreBasedIntent"),
        pydantic.Field(
            alias="isScoreBasedIntent",
            description="Whether this intent is a score-based intent, relying on PFR for scoring and pruning to the top intent.",
        ),
    ] = None
    """
    Whether this intent is a score-based intent, relying on PFR for scoring and pruning to the top intent.
    """

    is_tvm_intent: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isTvmIntent"),
        pydantic.Field(alias="isTvmIntent", description="Whether the intent is a media object tvm intent."),
    ] = None
    """
    Whether the intent is a media object tvm intent.
    """

    is_valid_smarthome_intent: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isValidSmarthomeIntent"),
        pydantic.Field(
            alias="isValidSmarthomeIntent",
            description="Whether the intent is a Smarthome-domain intent with valid device arguments.",
        ),
    ] = None
    """
    Whether the intent is a Smarthome-domain intent with valid device arguments.
    """

    is_video_intent: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isVideoIntent"),
        pydantic.Field(alias="isVideoIntent", description="Whether the intent is a media object video intent."),
    ] = None
    """
    Whether the intent is a media object video intent.
    """

    kscorer_rank: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="kscorerRank"),
        pydantic.Field(
            alias="kscorerRank",
            description="The rank order of the interpretation as determined by kscorer. The kscorer-determined dominant interpretation, if any, gets a rank of 0. The remaining N interpretations get a rank of 1 through N.",
        ),
    ] = None
    """
    The rank order of the interpretation as determined by kscorer. The kscorer-determined dominant interpretation, if any, gets a rank of 0. The remaining N interpretations get a rank of 1 through N.
    """

    laa_features: typing_extensions.Annotated[
        typing.Optional[AssistantGroundingRankerLaaFeatures],
        FieldMetadata(alias="laaFeatures"),
        pydantic.Field(
            alias="laaFeatures",
            description="Learn and adapt(go/laa) related features. Design doc: go/laa-profile-signal-for-grounding.",
        ),
    ] = None
    """
    Learn and adapt(go/laa) related features. Design doc: go/laa-profile-signal-for-grounding.
    """

    mask_candidate_level_features: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="maskCandidateLevelFeatures"),
        pydantic.Field(
            alias="maskCandidateLevelFeatures",
            description="This feature is always false / no-op in serving time. In training time, this feature may be set true on specific examples for weighted training where when this signal is true, only cross-intent level features are used for training and other candidate level features are masked (set as missing).",
        ),
    ] = None
    """
    This feature is always false / no-op in serving time. In training time, this feature may be set true on specific examples for weighted training where when this signal is true, only cross-intent level features are used for training and other candidate level features are masked (set as missing).
    """

    max_hgr_score_across_binding_sets: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="maxHgrScoreAcrossBindingSets"),
        pydantic.Field(
            alias="maxHgrScoreAcrossBindingSets",
            description="The maximum score assigned by the Horizontal Grounding Ranker (HGR) across all of the intent's binding sets.",
        ),
    ] = None
    """
    The maximum score assigned by the Horizontal Grounding Ranker (HGR) across all of the intent's binding sets.
    """

    nsp_rank: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="nspRank"),
        pydantic.Field(alias="nspRank", description="Rank of the intent as reported by NSP."),
    ] = None
    """
    Rank of the intent as reported by NSP.
    """

    num_alternative_hypothesis: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="numAlternativeHypothesis"),
        pydantic.Field(
            alias="numAlternativeHypothesis",
            description="Number of alternative hypotheses from speech recognition(S3).",
        ),
    ] = None
    """
    Number of alternative hypotheses from speech recognition(S3).
    """

    num_constraints: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="numConstraints"),
        pydantic.Field(
            alias="numConstraints",
            description="Sum of the number of constraints used by the Grounding Box to ground each variable.",
        ),
    ] = None
    """
    Sum of the number of constraints used by the Grounding Box to ground each variable.
    """

    num_constraints_satisfied: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="numConstraintsSatisfied"),
        pydantic.Field(
            alias="numConstraintsSatisfied",
            description="Sum of the number of constraints satisfied for each variable. Depending on the match score for a constraint, this number can be fractional and is in the range [0, num_constraints]. Populated by the Grounding Box.",
        ),
    ] = None
    """
    Sum of the number of constraints satisfied for each variable. Depending on the match score for a constraint, this number can be fractional and is in the range [0, num_constraints]. Populated by the Grounding Box.
    """

    num_groundable_args: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="numGroundableArgs"),
        pydantic.Field(
            alias="numGroundableArgs",
            description="Number of groundable arguments the intent has, populated by the Grounding Box.",
        ),
    ] = None
    """
    Number of groundable arguments the intent has, populated by the Grounding Box.
    """

    num_grounded_args: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="numGroundedArgs"),
        pydantic.Field(
            alias="numGroundedArgs",
            description="Number of grounded arguments the intent has, populated by the Grounding Box.",
        ),
    ] = None
    """
    Number of grounded arguments the intent has, populated by the Grounding Box.
    """

    num_variables: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="numVariables"),
        pydantic.Field(
            alias="numVariables",
            description="Signals as proposed in go/improved-grounding-signals. Number of arguments, possibly nested, that the Grounding Box tried to ground.",
        ),
    ] = None
    """
    Signals as proposed in go/improved-grounding-signals. Number of arguments, possibly nested, that the Grounding Box tried to ground.
    """

    num_variables_grounded: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="numVariablesGrounded"),
        pydantic.Field(
            alias="numVariablesGrounded",
            description="Number of arguments, possibly nested, that the Grounding Box was able to ground. This includes ambiguously grounded arguments.",
        ),
    ] = None
    """
    Number of arguments, possibly nested, that the Grounding Box was able to ground. This includes ambiguously grounded arguments.
    """

    parsing_score_mse8bucket_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="parsingScoreMse8BucketId"),
        pydantic.Field(
            alias="parsingScoreMse8BucketId",
            description="A ID corresponding to which bucket a given parsing score belongs in.",
        ),
    ] = None
    """
    A ID corresponding to which bucket a given parsing score belongs in.
    """

    phase: typing.Optional[AssistantPrefulfillmentRankerPrefulfillmentSignalsPhase] = pydantic.Field(default=None)
    """
    Query understanding phase the intent was produced in.
    """

    platinum_source: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="platinumSource"),
        pydantic.Field(
            alias="platinumSource",
            description='Whether the intent comes from the Sage IntentGenerator\'s "platinum" source, signifying high-confidence in quality.',
        ),
    ] = None
    """
    Whether the intent comes from the Sage IntentGenerator's "platinum" source, signifying high-confidence in quality.
    """

    pq2t_vs_assistant_ibst_cosine: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="pq2tVsAssistantIbstCosine"),
        pydantic.Field(
            alias="pq2tVsAssistantIbstCosine",
            description="Cosine similarity between predicted query-to-term model and assistant intent-type-based salient terms. This is intended to be only used for ACE ranking and only populated for assistant traffic.",
        ),
    ] = None
    """
    Cosine similarity between predicted query-to-term model and assistant intent-type-based salient terms. This is intended to be only used for ACE ranking and only populated for assistant traffic.
    """

    pq2t_vs_ibst_cosine: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="pq2tVsIbstCosine"),
        pydantic.Field(
            alias="pq2tVsIbstCosine",
            description="Cosine similarity between predicted query-to-term model and intent-type-based salient terms. This is intended to be used as a backoff to pq2t_vs_qibst_cosine if it is missing.",
        ),
    ] = None
    """
    Cosine similarity between predicted query-to-term model and intent-type-based salient terms. This is intended to be used as a backoff to pq2t_vs_qibst_cosine if it is missing.
    """

    predicted_intent_confidence: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="predictedIntentConfidence"),
        pydantic.Field(
            alias="predictedIntentConfidence",
            description="Intent confidence predicted by the AssistantVerticalClassifier QRewrite servlet.",
        ),
    ] = None
    """
    Intent confidence predicted by the AssistantVerticalClassifier QRewrite servlet.
    """

    ranker_name: typing_extensions.Annotated[
        typing.Optional[AssistantPrefulfillmentRankerPrefulfillmentSignalsRankerName],
        FieldMetadata(alias="rankerName"),
        pydantic.Field(
            alias="rankerName",
            description="Used in HGR to modify the ranker based on input experimental flag and intent name.",
        ),
    ] = None
    """
    Used in HGR to modify the ranker based on input experimental flag and intent name.
    """

    search_dispatch: typing_extensions.Annotated[
        typing.Optional[AssistantPrefulfillmentRankerPrefulfillmentSignalsSearchDispatch],
        FieldMetadata(alias="searchDispatch"),
        pydantic.Field(
            alias="searchDispatch",
            description="The determination made by the SearchDispatchingConfig as to whether and how this interpretation should be dispatched to Search.",
        ),
    ] = None
    """
    The determination made by the SearchDispatchingConfig as to whether and how this interpretation should be dispatched to Search.
    """

    smarthome_intent_metadata: typing_extensions.Annotated[
        typing.Optional[AssistantPfrSmartHomeIntentMetadata],
        FieldMetadata(alias="smarthomeIntentMetadata"),
        pydantic.Field(
            alias="smarthomeIntentMetadata",
            description="SmartHome intent metadata used for the SmartHome business-rules twiddler.",
        ),
    ] = None
    """
    SmartHome intent metadata used for the SmartHome business-rules twiddler.
    """

    sub_intent_type: typing_extensions.Annotated[
        typing.Optional[AssistantPrefulfillmentRankerPrefulfillmentSignalsSubIntentType],
        FieldMetadata(alias="subIntentType"),
        pydantic.Field(alias="subIntentType"),
    ] = None
    tiebreaking_metadata: typing_extensions.Annotated[
        typing.Optional[AssistantPfrTiebreakingMetadata],
        FieldMetadata(alias="tiebreakingMetadata"),
        pydantic.Field(alias="tiebreakingMetadata"),
    ] = None
    top_hypothesis_confidence: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="topHypothesisConfidence"),
        pydantic.Field(
            alias="topHypothesisConfidence",
            description="Average of per-word confidence for top speech recognition hypothesis. The value is from RecognizerHypothesisLog: http://google3/logs/proto/speech/service/recognizer_log.proto?l=848&rcl=281400256",
        ),
    ] = None
    """
    Average of per-word confidence for top speech recognition hypothesis. The value is from RecognizerHypothesisLog: http://google3/logs/proto/speech/service/recognizer_log.proto?l=848&rcl=281400256
    """

    uses_grounding_box: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="usesGroundingBox"),
        pydantic.Field(
            alias="usesGroundingBox", description="Whether the interpretation should run through grounding box or not."
        ),
    ] = None
    """
    Whether the interpretation should run through grounding box or not.
    """

    vertical_confidence_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="verticalConfidenceScore"),
        pydantic.Field(
            alias="verticalConfidenceScore",
            description="Horizontal feature that stores information about confidence scores for each resolution within the binding set.",
        ),
    ] = None
    """
    Horizontal feature that stores information about confidence scores for each resolution within the binding set.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
