

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .geostore_feature_id_proto import GeostoreFeatureIdProto
from .geostore_point_proto import GeostorePointProto
from .knowledge_answers_intent_query_annotation_layer_signals import KnowledgeAnswersIntentQueryAnnotationLayerSignals
from .knowledge_answers_intent_query_argument_provenance import KnowledgeAnswersIntentQueryArgumentProvenance
from .knowledge_answers_intent_query_argument_signals_context_resolution import (
    KnowledgeAnswersIntentQueryArgumentSignalsContextResolution,
)
from .knowledge_answers_intent_query_argument_signals_location_type import (
    KnowledgeAnswersIntentQueryArgumentSignalsLocationType,
)
from .knowledge_answers_intent_query_argument_signals_source import KnowledgeAnswersIntentQueryArgumentSignalsSource
from .knowledge_answers_intent_query_argument_signals_value_source import (
    KnowledgeAnswersIntentQueryArgumentSignalsValueSource,
)
from .knowledge_answers_intent_query_argument_signals_webref_list_source import (
    KnowledgeAnswersIntentQueryArgumentSignalsWebrefListSource,
)
from .knowledge_answers_intent_query_collection_membership import KnowledgeAnswersIntentQueryCollectionMembership
from .knowledge_answers_intent_query_grounding_signals import KnowledgeAnswersIntentQueryGroundingSignals
from .knowledge_answers_intent_query_implied_entity import KnowledgeAnswersIntentQueryImpliedEntity
from .knowledge_answers_intent_query_location_markers_signals import KnowledgeAnswersIntentQueryLocationMarkersSignals
from .knowledge_answers_intent_query_media_entity_signals import KnowledgeAnswersIntentQueryMediaEntitySignals
from .knowledge_answers_intent_query_munin_signals import KnowledgeAnswersIntentQueryMuninSignals
from .knowledge_answers_intent_query_on_device_annotation_signals import (
    KnowledgeAnswersIntentQueryOnDeviceAnnotationSignals,
)
from .knowledge_answers_intent_query_relatedness_signals import KnowledgeAnswersIntentQueryRelatednessSignals
from .knowledge_answers_intent_query_response_meaning_signals_response_meaning_signals import (
    KnowledgeAnswersIntentQueryResponseMeaningSignalsResponseMeaningSignals,
)
from .knowledge_answers_intent_query_saft_signals import KnowledgeAnswersIntentQuerySaftSignals
from .knowledge_answers_intent_query_shopping_ids import KnowledgeAnswersIntentQueryShoppingIds
from .knowledge_answers_intent_query_support_transfer_signals import KnowledgeAnswersIntentQuerySupportTransferSignals
from .knowledge_answers_value_type import KnowledgeAnswersValueType
from .localsearch_chain_id import LocalsearchChainId
from .logs_semantic_interpretation_intent_query_support_transfer_rule import (
    LogsSemanticInterpretationIntentQuerySupportTransferRule,
)
from .logs_semantic_interpretation_intent_query_webref_entity_relationship import (
    LogsSemanticInterpretationIntentQueryWebrefEntityRelationship,
)
from .nlp_semantic_parsing_expression_status import NlpSemanticParsingExpressionStatus
from .nlp_semantic_parsing_q_ref_annotation_entity_relationship import (
    NlpSemanticParsingQRefAnnotationEntityRelationship,
)
from .nlp_semantic_parsing_related_entity import NlpSemanticParsingRelatedEntity
from .universalsearch_new_packer_knowledge_result_support import UniversalsearchNewPackerKnowledgeResultSupport


class KnowledgeAnswersIntentQueryArgumentSignals(UniversalBaseModel):
    """
    A message representing the signals associated with an argument. NEXT ID TO USE: 62 For //depot/google3/logs/proto/knowledge/interpretation/intent_query.proto in the "ThenChange", fields under Argument.signals in the serving proto are stored directly under Argument on the logging side. For example, see http://google3/nlp/semantic_parsing/data_management/logs/web_logs/semantic_logging_converters/semantic_logging_request_argument_converter.cc?l=58&rcl=322925428. LINT.IfChange
    """

    added_by_close_answers: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="addedByCloseAnswers"),
        pydantic.Field(
            alias="addedByCloseAnswers",
            description="Whether this argument was added by CloseAnswers in Postref. This bit is used to mark the corresponding interpretation/intent query as such by setting is_close_interpretation bit.",
        ),
    ] = None
    """
    Whether this argument was added by CloseAnswers in Postref. This bit is used to mark the corresponding interpretation/intent query as such by setting is_close_interpretation bit.
    """

    allowed_fuzzy_match: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowedFuzzyMatch"),
        pydantic.Field(alias="allowedFuzzyMatch", description="For this argument, backend performed fuzzy match."),
    ] = None
    """
    For this argument, backend performed fuzzy match.
    """

    annotated_relationship: typing_extensions.Annotated[
        typing.Optional[typing.List[LogsSemanticInterpretationIntentQueryWebrefEntityRelationship]],
        FieldMetadata(alias="annotatedRelationship"),
        pydantic.Field(alias="annotatedRelationship", description="Relationships between entities"),
    ] = None
    """
    Relationships between entities
    """

    annotation_layer_signals: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryAnnotationLayerSignals],
        FieldMetadata(alias="annotationLayerSignals"),
        pydantic.Field(
            alias="annotationLayerSignals", description="Signals to facilitate orchestration of TUIG annotations."
        ),
    ] = None
    """
    Signals to facilitate orchestration of TUIG annotations.
    """

    chain_id: typing_extensions.Annotated[
        typing.Optional[typing.List[LocalsearchChainId]],
        FieldMetadata(alias="chainId"),
        pydantic.Field(
            alias="chainId",
            description='One or more ChainIds from a ChainAnnotation whose "organization_mid" matches the MID. As of 2021-01 multiple chain_ids may be specified if the organization for MID controls multiple chains. See go/chains-lckp-robust-triggering for motivation.',
        ),
    ] = None
    """
    One or more ChainIds from a ChainAnnotation whose "organization_mid" matches the MID. As of 2021-01 multiple chain_ids may be specified if the organization for MID controls multiple chains. See go/chains-lckp-robust-triggering for motivation.
    """

    cluster_info: typing_extensions.Annotated[
        typing.Optional["QualityViewsExtractionClusterInfo"],
        FieldMetadata(alias="clusterInfo"),
        pydantic.Field(
            alias="clusterInfo",
            description="If the literal.obj_type of the argument value is ID (Entity), this stores cluster scoring information for that entity, if the entity belongs to a cluster.",
        ),
    ] = None
    """
    If the literal.obj_type of the argument value is ID (Entity), this stores cluster scoring information for that entity, if the entity belongs to a cluster.
    """

    collection_membership: typing_extensions.Annotated[
        typing.Optional[typing.List[KnowledgeAnswersIntentQueryCollectionMembership]],
        FieldMetadata(alias="collectionMembership"),
        pydantic.Field(
            alias="collectionMembership",
            description="If the literal.obj_type of the argument value is ID (Entity), this represents the collection that the entity in this argument is a member of.",
        ),
    ] = None
    """
    If the literal.obj_type of the argument value is ID (Entity), this represents the collection that the entity in this argument is a member of.
    """

    context_resolution: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryArgumentSignalsContextResolution],
        FieldMetadata(alias="contextResolution"),
        pydantic.Field(
            alias="contextResolution",
            description='How this argument was resolved through context from a previous query. Examples: obama -> "he" is resolved from the Obama entity starbucks -> Q2 is resolved from the list of shops (Attentional Entities)',
        ),
    ] = None
    """
    How this argument was resolved through context from a previous query. Examples: obama -> "he" is resolved from the Obama entity starbucks -> Q2 is resolved from the list of shops (Attentional Entities)
    """

    deprecated_freebase_type: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="deprecatedFreebaseType"),
        pydantic.Field(
            alias="deprecatedFreebaseType",
            description="If the literal.obj_type of the argument value is ID (Entity), this represents freebase types of the entity in this argument.",
        ),
    ] = None
    """
    If the literal.obj_type of the argument value is ID (Entity), this represents freebase types of the entity in this argument.
    """

    deprecated_supporting_mid: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="deprecatedSupportingMid"),
        pydantic.Field(
            alias="deprecatedSupportingMid",
            description='A list of mids that "support" this argument in voting, i.e., results that support these mids will be treated as if they support the argument. This field has been deprecated in favor of related_entity. b/27363861',
        ),
    ] = None
    """
    A list of mids that "support" this argument in voting, i.e., results that support these mids will be treated as if they support the argument. This field has been deprecated in favor of related_entity. b/27363861
    """

    entity_number: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="entityNumber"),
        pydantic.Field(
            alias="entityNumber",
            description="Signals about what other entities this entity implies / is implied by. This is useful for grounding. Example: b/138388207: suppressing song intents if the artist entity doesn't link to the song title. This value specifies the order of annotations in a QRef annotation chain so they can refer to each other.",
        ),
    ] = None
    """
    Signals about what other entities this entity implies / is implied by. This is useful for grounding. Example: b/138388207: suppressing song intents if the artist entity doesn't link to the song title. This value specifies the order of annotations in a QRef annotation chain so they can refer to each other.
    """

    entity_relationship: typing_extensions.Annotated[
        typing.Optional[typing.List[NlpSemanticParsingQRefAnnotationEntityRelationship]],
        FieldMetadata(alias="entityRelationship"),
        pydantic.Field(
            alias="entityRelationship",
            description="Signals about what other entities this entity implies / is implied by. This is useful for grounding. Example: b/138388207: suppressing song intents if the artist entity doesn't link to the song title.",
        ),
    ] = None
    """
    Signals about what other entities this entity implies / is implied by. This is useful for grounding. Example: b/138388207: suppressing song intents if the artist entity doesn't link to the song title.
    """

    expression_status: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingExpressionStatus],
        FieldMetadata(alias="expressionStatus"),
        pydantic.Field(
            alias="expressionStatus",
            description="Status indicating whether the user has completely expressed the semantics of the argument.",
        ),
    ] = None
    """
    Status indicating whether the user has completely expressed the semantics of the argument.
    """

    from_manual_symbol_annotation: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="fromManualSymbolAnnotation"),
        pydantic.Field(
            alias="fromManualSymbolAnnotation",
            description="Whether the argument entity comes from a manual graphic symbol annotation. This is later used as a heuristic for poor web result quality.",
        ),
    ] = None
    """
    Whether the argument entity comes from a manual graphic symbol annotation. This is later used as a heuristic for poor web result quality.
    """

    from_symbol_annotation: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="fromSymbolAnnotation"),
        pydantic.Field(
            alias="fromSymbolAnnotation",
            description="Whether the argument entity comes from a graphic symbol annotation. This is later used as a heuristic for poor web result quality.",
        ),
    ] = None
    """
    Whether the argument entity comes from a graphic symbol annotation. This is later used as a heuristic for poor web result quality.
    """

    gaia_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="gaiaId"),
        pydantic.Field(alias="gaiaId", description="The gaia id for the entity (person or plus page)."),
    ] = None
    """
    The gaia id for the entity (person or plus page).
    """

    grounding_signals: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryGroundingSignals],
        FieldMetadata(alias="groundingSignals"),
        pydantic.Field(alias="groundingSignals"),
    ] = None
    is_a_ungrounded_type_of: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="isAUngroundedTypeOf"),
        pydantic.Field(
            alias="isAUngroundedTypeOf",
            description='If the argument is entity, the ungrounded type the entity is. For example, the entity argument is /m/0p83l (Jasmine), the value of this field should be "Plant" if it is present.',
        ),
    ] = None
    """
    If the argument is entity, the ungrounded type the entity is. For example, the entity argument is /m/0p83l (Jasmine), the value of this field should be "Plant" if it is present.
    """

    is_default_value: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isDefaultValue"),
        pydantic.Field(
            alias="isDefaultValue",
            description="If true, the value of the argument is populated with the default value specified by the system if the value can't be inferred from the input query. In IntentConfig case, the default value is specified by using IntentConfig.slot.default_value.",
        ),
    ] = None
    """
    If true, the value of the argument is populated with the default value specified by the system if the value can't be inferred from the input query. In IntentConfig case, the default value is specified by using IntentConfig.slot.default_value.
    """

    is_enum: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isEnum"),
        pydantic.Field(
            alias="isEnum",
            description="Set when the argument has an enum value - a normalized_string_type from the intent catalog.",
        ),
    ] = None
    """
    Set when the argument has an enum value - a normalized_string_type from the intent catalog.
    """

    is_eval_data_heuristic: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isEvalDataHeuristic"),
        pydantic.Field(
            alias="isEvalDataHeuristic",
            description="Set when the eval_data was not derived at parsing time, but heuristically determined by matching the ArgumentValue to an annotation/query fragment.",
        ),
    ] = None
    """
    Set when the eval_data was not derived at parsing time, but heuristically determined by matching the ArgumentValue to an annotation/query fragment.
    """

    is_genie_annotation: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isGenieAnnotation"),
        pydantic.Field(
            alias="isGenieAnnotation",
            description="Whether this annotation was propagated as part of a Genie rewrite (go/genie-aqua).",
        ),
    ] = None
    """
    Whether this annotation was propagated as part of a Genie rewrite (go/genie-aqua).
    """

    is_intentgen_annotation: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isIntentgenAnnotation"),
        pydantic.Field(
            alias="isIntentgenAnnotation",
            description="Whether this argument was annotated by Intentgen QUIK model (go/intentgen-quik)",
        ),
    ] = None
    """
    Whether this argument was annotated by Intentgen QUIK model (go/intentgen-quik)
    """

    is_nimble_annotation: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isNimbleAnnotation"),
        pydantic.Field(
            alias="isNimbleAnnotation",
            description="Whether this argument was annotated by nimble (go/nimble-annotator)",
        ),
    ] = None
    """
    Whether this argument was annotated by nimble (go/nimble-annotator)
    """

    location: typing.Optional[GeostorePointProto] = pydantic.Field(default=None)
    """
    Entity location information (latitude/longitude) from freebase.
    """

    location_classification_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="locationClassificationScore"),
        pydantic.Field(
            alias="locationClassificationScore", description="Confidence score of this argument being a location."
        ),
    ] = None
    """
    Confidence score of this argument being a location.
    """

    location_markers_signals: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryLocationMarkersSignals],
        FieldMetadata(alias="locationMarkersSignals"),
        pydantic.Field(
            alias="locationMarkersSignals",
            description="The usual semantic role associated with the signal from lightweight tokens attached to this argument span.",
        ),
    ] = None
    """
    The usual semantic role associated with the signal from lightweight tokens attached to this argument span.
    """

    location_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryArgumentSignalsLocationType],
        FieldMetadata(alias="locationType"),
        pydantic.Field(
            alias="locationType",
            description="The type category for the location stored in this Argument, if it exists.",
        ),
    ] = None
    """
    The type category for the location stored in this Argument, if it exists.
    """

    media_entity_signals: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryMediaEntitySignals],
        FieldMetadata(alias="mediaEntitySignals"),
        pydantic.Field(alias="mediaEntitySignals", description="Signals about the media entity for this argument."),
    ] = None
    """
    Signals about the media entity for this argument.
    """

    merged_implied_entity: typing_extensions.Annotated[
        typing.Optional[typing.List[KnowledgeAnswersIntentQueryImpliedEntity]],
        FieldMetadata(alias="mergedImpliedEntity"),
        pydantic.Field(
            alias="mergedImpliedEntity",
            description="List of QRef implied entities merged into this entity during parsing. Clients should not rely on the order, as it is derivation-dependent.",
        ),
    ] = None
    """
    List of QRef implied entities merged into this entity during parsing. Clients should not rely on the order, as it is derivation-dependent.
    """

    mid_equivalent_to_collection: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="midEquivalentToCollection"),
        pydantic.Field(
            alias="midEquivalentToCollection",
            description="For collection arguments, it is useful to save what was the original mid that qref annotated. For example, if the collection is /collection/films, we'll have the mid for /en/film here (/m/02vxn).",
        ),
    ] = None
    """
    For collection arguments, it is useful to save what was the original mid that qref annotated. For example, if the collection is /collection/films, we'll have the mid for /en/film here (/m/02vxn).
    """

    multiple_horizontal_list_selection_matches: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="multipleHorizontalListSelectionMatches"),
        pydantic.Field(
            alias="multipleHorizontalListSelectionMatches",
            description="Whether there were multiple equally good matches from horizontal_list_selection.",
        ),
    ] = None
    """
    Whether there were multiple equally good matches from horizontal_list_selection.
    """

    munin_signals: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryMuninSignals],
        FieldMetadata(alias="muninSignals"),
        pydantic.Field(alias="muninSignals", description="Signals derived from Munin Function call annotations."),
    ] = None
    """
    Signals derived from Munin Function call annotations.
    """

    on_device_annotation_signals: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryOnDeviceAnnotationSignals],
        FieldMetadata(alias="onDeviceAnnotationSignals"),
        pydantic.Field(alias="onDeviceAnnotationSignals", description="Additional signals for on-device annotations."),
    ] = None
    """
    Additional signals for on-device annotations.
    """

    oyster_id: typing_extensions.Annotated[
        typing.Optional[GeostoreFeatureIdProto],
        FieldMetadata(alias="oysterId"),
        pydantic.Field(
            alias="oysterId",
            description="The oyster feature id. NOTE: As of Mar 2017, the cell ID field of the feature ID might not be set. See http://b/35447230#comment10",
        ),
    ] = None
    """
    The oyster feature id. NOTE: As of Mar 2017, the cell ID field of the feature ID might not be set. See http://b/35447230#comment10
    """

    parsed_due_to_experiment: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="parsedDueToExperiment"),
        pydantic.Field(
            alias="parsedDueToExperiment",
            description="Experiment ID for experiments that were used to parse this FunctionCall. Empty indicates no experiments used.",
        ),
    ] = None
    """
    Experiment ID for experiments that were used to parse this FunctionCall. Empty indicates no experiments used.
    """

    personal_entity: typing_extensions.Annotated[
        typing.Optional[typing.List["KnowledgeAnswersIntentQueryPersonalEntity"]],
        FieldMetadata(alias="personalEntity"),
        pydantic.Field(
            alias="personalEntity",
            description='Personal entities are compound entities made up of entities and their attributes, where the entities can be compound too. E.g., "my father\'s mother" can have a summary node annotation of "Mother(Father(Myself))"',
        ),
    ] = None
    """
    Personal entities are compound entities made up of entities and their attributes, where the entities can be compound too. E.g., "my father's mother" can have a summary node annotation of "Mother(Father(Myself))"
    """

    provenance: typing.Optional[typing.List[KnowledgeAnswersIntentQueryArgumentProvenance]] = pydantic.Field(
        default=None
    )
    """
    Information about where the value of this argument came from. For example, it could have been explicitly provided in the query, pulled in from the previous state, or pulled from attentional entities.
    """

    qref_confidence_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="qrefConfidenceScore"),
        pydantic.Field(alias="qrefConfidenceScore", description="The QRef confidence score for an entity argument."),
    ] = None
    """
    The QRef confidence score for an entity argument.
    """

    qref_interpretation_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="qrefInterpretationIndex"),
        pydantic.Field(
            alias="qrefInterpretationIndex",
            description='The index of the QueryJoin interpretation from which this annotation is taken. We copy over the value given by nlp.semantic_parsing.annotators.QrefAnnotator. The value will be "-1" if the annotation is coming from low confidence Qref annotations. NOTE - this is generated from as QRef\'s interetation_number.',
        ),
    ] = None
    """
    The index of the QueryJoin interpretation from which this annotation is taken. We copy over the value given by nlp.semantic_parsing.annotators.QrefAnnotator. The value will be "-1" if the annotation is coming from low confidence Qref annotations. NOTE - this is generated from as QRef's interetation_number.
    """

    raw_query_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rawQueryText"),
        pydantic.Field(
            alias="rawQueryText",
            description="A copy of the span of canonical (raw) parser input text corresponding to this annotation.",
        ),
    ] = None
    """
    A copy of the span of canonical (raw) parser input text corresponding to this annotation.
    """

    related_entity: typing_extensions.Annotated[
        typing.Optional[typing.List[NlpSemanticParsingRelatedEntity]],
        FieldMetadata(alias="relatedEntity"),
        pydantic.Field(
            alias="relatedEntity",
            description="List of entities that are semantically related to the argument as well as details of the relationship.",
        ),
    ] = None
    """
    List of entities that are semantically related to the argument as well as details of the relationship.
    """

    relatedness_signals: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryRelatednessSignals],
        FieldMetadata(alias="relatednessSignals"),
        pydantic.Field(
            alias="relatednessSignals",
            description="Relatedness Matrix signals about this argument, e.g., query_popularity.",
        ),
    ] = None
    """
    Relatedness Matrix signals about this argument, e.g., query_popularity.
    """

    resolved_from_context: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="resolvedFromContext"),
        pydantic.Field(
            alias="resolvedFromContext",
            description='Whether this argument was resolved through context from a previous query. Examples: obama -> "he" is resolved from the Obama entity starbucks -> Q2 is resolved from the list of shops',
        ),
    ] = None
    """
    Whether this argument was resolved through context from a previous query. Examples: obama -> "he" is resolved from the Obama entity starbucks -> Q2 is resolved from the list of shops
    """

    resolved_from_pronoun: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="resolvedFromPronoun"),
        pydantic.Field(
            alias="resolvedFromPronoun",
            description="Whether this argument was resolved from a pronoun mention in the query. Eg: [how old was obama when *he* became president]",
        ),
    ] = None
    """
    Whether this argument was resolved from a pronoun mention in the query. Eg: [how old was obama when *he* became president]
    """

    response_meaning_signals: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryResponseMeaningSignalsResponseMeaningSignals],
        FieldMetadata(alias="responseMeaningSignals"),
        pydantic.Field(alias="responseMeaningSignals"),
    ] = None
    result_support: typing_extensions.Annotated[
        typing.Optional[typing.List[UniversalsearchNewPackerKnowledgeResultSupport]],
        FieldMetadata(alias="resultSupport"),
        pydantic.Field(alias="resultSupport", description="The list of result supports for this Argument."),
    ] = None
    """
    The list of result supports for this Argument.
    """

    saft_signals: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQuerySaftSignals],
        FieldMetadata(alias="saftSignals"),
        pydantic.Field(alias="saftSignals", description="Signals derived from SAFT."),
    ] = None
    """
    Signals derived from SAFT.
    """

    shopping_ids: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryShoppingIds],
        FieldMetadata(alias="shoppingIds"),
        pydantic.Field(alias="shoppingIds", description="Equivalent shopping ids for the argument."),
    ] = None
    """
    Equivalent shopping ids for the argument.
    """

    source: typing.Optional[KnowledgeAnswersIntentQueryArgumentSignalsSource] = pydantic.Field(default=None)
    """
    What added this argument.
    """

    support_transfer_rules: typing_extensions.Annotated[
        typing.Optional[typing.List[LogsSemanticInterpretationIntentQuerySupportTransferRule]],
        FieldMetadata(alias="supportTransferRules"),
        pydantic.Field(alias="supportTransferRules", description="go/stbr supportthis is an"),
    ] = None
    """
    go/stbr supportthis is an
    """

    support_transfer_signals: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQuerySupportTransferSignals],
        FieldMetadata(alias="supportTransferSignals"),
        pydantic.Field(alias="supportTransferSignals", description="Support Transfer signals for this entity."),
    ] = None
    """
    Support Transfer signals for this entity.
    """

    ungrounded_value_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersValueType],
        FieldMetadata(alias="ungroundedValueType"),
        pydantic.Field(
            alias="ungroundedValueType",
            description="Type of ungrounded argument. It is exclusively used when simple_value.ungrounded_value is populated.",
        ),
    ] = None
    """
    Type of ungrounded argument. It is exclusively used when simple_value.ungrounded_value is populated.
    """

    value_source: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryArgumentSignalsValueSource],
        FieldMetadata(alias="valueSource"),
        pydantic.Field(alias="valueSource", description="What added the argument value."),
    ] = None
    """
    What added the argument value.
    """

    webref_entities_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="webrefEntitiesIndex"),
        pydantic.Field(
            alias="webrefEntitiesIndex",
            description="Webref entity index for this argument, necessary for interpreting the relationship structure, and the list to index into. Specifically we need this to understand qref implications since they edges are represented with entity indexes.",
        ),
    ] = None
    """
    Webref entity index for this argument, necessary for interpreting the relationship structure, and the list to index into. Specifically we need this to understand qref implications since they edges are represented with entity indexes.
    """

    webref_list_source: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryArgumentSignalsWebrefListSource],
        FieldMetadata(alias="webrefListSource"),
        pydantic.Field(alias="webrefListSource", description="This represents which list entities index refers to."),
    ] = None
    """
    This represents which list entities index refers to.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .quality_views_extraction_cluster_info import QualityViewsExtractionClusterInfo
from .knowledge_answers_intent_query_personal_entity import KnowledgeAnswersIntentQueryPersonalEntity

update_forward_refs(
    KnowledgeAnswersIntentQueryArgumentSignals,
    KnowledgeAnswersIntentQueryPersonalEntity=KnowledgeAnswersIntentQueryPersonalEntity,
    QualityViewsExtractionClusterInfo=QualityViewsExtractionClusterInfo,
)
