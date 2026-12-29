

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .copley_source_type_list import CopleySourceTypeList
from .geostore_feature_id_proto import GeostoreFeatureIdProto
from .geostore_point_proto import GeostorePointProto
from .nlp_semantic_parsing_entity_source_data import NlpSemanticParsingEntitySourceData
from .nlp_semantic_parsing_q_ref_annotation_collection_membership import (
    NlpSemanticParsingQRefAnnotationCollectionMembership,
)
from .nlp_semantic_parsing_q_ref_annotation_entity_relationship import (
    NlpSemanticParsingQRefAnnotationEntityRelationship,
)
from .nlp_semantic_parsing_q_ref_annotation_merlot_category_data import (
    NlpSemanticParsingQRefAnnotationMerlotCategoryData,
)
from .nlp_semantic_parsing_q_ref_annotation_sub_cluster import NlpSemanticParsingQRefAnnotationSubCluster
from .nlp_semantic_parsing_related_entity import NlpSemanticParsingRelatedEntity
from .proto2bridge_message_set import Proto2BridgeMessageSet
from .repository_webref_lightweight_tokens_matched_lightweight_token import (
    RepositoryWebrefLightweightTokensMatchedLightweightToken,
)


class NlpSemanticParsingQRefAnnotation(UniversalBaseModel):
    """
    The QRefAnnotator annotates spans of input with freebase-ids and collection-information. NEXT ID TO USE: 41
    """

    added_by_close_answers: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="addedByCloseAnswers"),
        pydantic.Field(
            alias="addedByCloseAnswers",
            description="Whether this qref annotation was created by CloseAnswers on Postref. Annotations of this type don't correspond to a particular mention of the entity on the query but rather to an interpretation of the full query.",
        ),
    ] = None
    """
    Whether this qref annotation was created by CloseAnswers on Postref. Annotations of this type don't correspond to a particular mention of the entity on the query but rather to an interpretation of the full query.
    """

    annotated_span: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="annotatedSpan"),
        pydantic.Field(
            alias="annotatedSpan",
            description="A copy of the span of canonical (raw) parser input text corresponding to this annotation.",
        ),
    ] = None
    """
    A copy of the span of canonical (raw) parser input text corresponding to this annotation.
    """

    attribute_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="attributeId"),
        pydantic.Field(alias="attributeId", description="Attribute ID of a personal_summary_node_child."),
    ] = None
    """
    Attribute ID of a personal_summary_node_child.
    """

    cluster_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="clusterId"),
        pydantic.Field(alias="clusterId", description="The ID of the cluster (set entity) this entity belongs to."),
    ] = None
    """
    The ID of the cluster (set entity) this entity belongs to.
    """

    cluster_set_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="clusterSetScore"),
        pydantic.Field(alias="clusterSetScore", description="Cluster set qref confidence score."),
    ] = None
    """
    Cluster set qref confidence score.
    """

    cluster_sibling_mid: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="clusterSiblingMid"),
        pydantic.Field(alias="clusterSiblingMid", description="The set of mids that are members of the same cluster."),
    ] = None
    """
    The set of mids that are members of the same cluster.
    """

    collection_membership: typing_extensions.Annotated[
        typing.Optional[typing.List[NlpSemanticParsingQRefAnnotationCollectionMembership]],
        FieldMetadata(alias="collectionMembership"),
        pydantic.Field(alias="collectionMembership"),
    ] = None
    confidence_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="confidenceScore"),
        pydantic.Field(
            alias="confidenceScore", description="The confidence (in [0, 1]) of the entity being correctly annotated."
        ),
    ] = None
    """
    The confidence (in [0, 1]) of the entity being correctly annotated.
    """

    deprecated_equivalent_mids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="deprecatedEquivalentMids"),
        pydantic.Field(
            alias="deprecatedEquivalentMids",
            description="DEPRECATED: Equivalent ids (e.g. de-duped mids) for this entity.",
        ),
    ] = None
    """
    DEPRECATED: Equivalent ids (e.g. de-duped mids) for this entity.
    """

    deprecated_mdvc_supporting_mid: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="deprecatedMdvcSupportingMid"),
        pydantic.Field(
            alias="deprecatedMdvcSupportingMid",
            description="DEPRECATED: Higher level id's that support the given id. This field has been deprecated in favor of related_entity. b/27363861",
        ),
    ] = None
    """
    DEPRECATED: Higher level id's that support the given id. This field has been deprecated in favor of related_entity. b/27363861
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(
            alias="displayName",
            description='Copy the display info. This can be used by annotators to give grammars a canonical name for an entity. For instance, the media grammar could use it to output the same canonical name for "rock music" and "rock".',
        ),
    ] = None
    """
    Copy the display info. This can be used by annotators to give grammars a canonical name for an entity. For instance, the media grammar could use it to output the same canonical name for "rock music" and "rock".
    """

    entity_number: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="entityNumber"),
        pydantic.Field(
            alias="entityNumber",
            description="The index of the entity from which this annotation is obtained, within the WebrefEntities message in the interpretation defined by interpretation_number, above.",
        ),
    ] = None
    """
    The index of the entity from which this annotation is obtained, within the WebrefEntities message in the interpretation defined by interpretation_number, above.
    """

    entity_relationship: typing_extensions.Annotated[
        typing.Optional[typing.List[NlpSemanticParsingQRefAnnotationEntityRelationship]],
        FieldMetadata(alias="entityRelationship"),
        pydantic.Field(
            alias="entityRelationship",
            description="The relationship information from QRef. Only included if the QRefAnnotator is initialised with include_annotated_relationships.",
        ),
    ] = None
    """
    The relationship information from QRef. Only included if the QRefAnnotator is initialised with include_annotated_relationships.
    """

    entity_source_data: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingEntitySourceData],
        FieldMetadata(alias="entitySourceData"),
        pydantic.Field(
            alias="entitySourceData",
            description="Holds information about the backends which contributed to this entity.",
        ),
    ] = None
    """
    Holds information about the backends which contributed to this entity.
    """

    freebase_mid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="freebaseMid"),
        pydantic.Field(alias="freebaseMid", description="The mid of the entity in freebase associated with this span."),
    ] = None
    """
    The mid of the entity in freebase associated with this span.
    """

    gaia_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="gaiaId"),
        pydantic.Field(
            alias="gaiaId",
            description="The Gaia ID for this entity. This is populated generally for people and businesses.",
        ),
    ] = None
    """
    The Gaia ID for this entity. This is populated generally for people and businesses.
    """

    global_product_cluster_id: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="globalProductClusterId"),
        pydantic.Field(
            alias="globalProductClusterId",
            description="The shopping global product cluster id(s) of the annotated entity (in KG, the key(s) of type /business/variant_cluster).",
        ),
    ] = None
    """
    The shopping global product cluster id(s) of the annotated entity (in KG, the key(s) of type /business/variant_cluster).
    """

    interpretation_number: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="interpretationNumber"),
        pydantic.Field(
            alias="interpretationNumber",
            description="The index of the QueryJoin interpretation from which this annotation was obtained. This field is not used for entities coming from low-confidence annotations, since such entities are not included in any interpretation.",
        ),
    ] = None
    """
    The index of the QueryJoin interpretation from which this annotation was obtained. This field is not used for entities coming from low-confidence annotations, since such entities are not included in any interpretation.
    """

    is_mdvc_dimension: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isMdvcDimension"),
        pydantic.Field(
            alias="isMdvcDimension",
            description="True if this entity is an mdvc dimension of some other annotated entity. Only included if the QRefAnnotator is initialised with include_annotated_relationships.",
        ),
    ] = None
    """
    True if this entity is an mdvc dimension of some other annotated entity. Only included if the QRefAnnotator is initialised with include_annotated_relationships.
    """

    is_nimble_annotation: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isNimbleAnnotation"),
        pydantic.Field(
            alias="isNimbleAnnotation",
            description="Whether this annotation originates from nimble. (go/nimble-annotator)",
        ),
    ] = None
    """
    Whether this annotation originates from nimble. (go/nimble-annotator)
    """

    location: typing.Optional[GeostorePointProto] = pydantic.Field(default=None)
    """
    The center point of this location. This is either directly provided by the FeatureProto.center field or the centroid using the points of the polygon in the FeatureProto.
    """

    location_type: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="locationType"),
        pydantic.Field(
            alias="locationType",
            description="The location type of the entity, as an int32 representing a TypeCategory enum value. For example, this could be TYPE_LOCALITY (37) or TYPE_COUNTRY (33). We store this type as an int because including FeatureProto would cause java/com/google/ads/adh/pipeline/bigquery:ProtoCatalog to become too large, resulting in OOM errors.",
        ),
    ] = None
    """
    The location type of the entity, as an int32 representing a TypeCategory enum value. For example, this could be TYPE_LOCALITY (37) or TYPE_COUNTRY (33). We store this type as an int because including FeatureProto would cause java/com/google/ads/adh/pipeline/bigquery:ProtoCatalog to become too large, resulting in OOM errors.
    """

    low_confidence: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="lowConfidence"),
        pydantic.Field(
            alias="lowConfidence",
            description="Whether this entity is low confidence. Not used. Currently whitelisted entities below min_confidence threshold are marked as low confidence and maybe not trusted by downstreams.",
        ),
    ] = None
    """
    Whether this entity is low confidence. Not used. Currently whitelisted entities below min_confidence threshold are marked as low confidence and maybe not trusted by downstreams.
    """

    matched_lightweight_token: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefLightweightTokensMatchedLightweightToken]],
        FieldMetadata(alias="matchedLightweightToken"),
        pydantic.Field(alias="matchedLightweightToken"),
    ] = None
    mdvc_child: typing_extensions.Annotated[
        typing.Optional[typing.List["NlpSemanticParsingQRefAnnotation"]],
        FieldMetadata(alias="mdvcChild"),
        pydantic.Field(
            alias="mdvcChild",
            description="Nested annotations that represent subparts of the given mdvc full annotation. An MDVC full annotation is outputted as the summary node as the root node, and all the children of it as leaves (mdvc_child). QRef outputs a graph of relationships between the mdvc enties, and for mdvc full the aquatator nests the relevant children inside the summary node's proto.",
        ),
    ] = None
    """
    Nested annotations that represent subparts of the given mdvc full annotation. An MDVC full annotation is outputted as the summary node as the root node, and all the children of it as leaves (mdvc_child). QRef outputs a graph of relationships between the mdvc enties, and for mdvc full the aquatator nests the relevant children inside the summary node's proto.
    """

    mdvc_verticals: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="mdvcVerticals"),
        pydantic.Field(alias="mdvcVerticals", description="The set of verticals this summary node belongs to."),
    ] = None
    """
    The set of verticals this summary node belongs to.
    """

    merged_implied_entity: typing_extensions.Annotated[
        typing.Optional[typing.List["NlpSemanticParsingQRefAnnotation"]],
        FieldMetadata(alias="mergedImpliedEntity"),
        pydantic.Field(
            alias="mergedImpliedEntity",
            description="A list of any implied entities merged into this annotation during parsing. Order is derivation-dependent.",
        ),
    ] = None
    """
    A list of any implied entities merged into this annotation during parsing. Order is derivation-dependent.
    """

    merlot_category: typing_extensions.Annotated[
        typing.Optional[typing.List[NlpSemanticParsingQRefAnnotationMerlotCategoryData]],
        FieldMetadata(alias="merlotCategory"),
        pydantic.Field(alias="merlotCategory"),
    ] = None
    other_metadata: typing_extensions.Annotated[
        typing.Optional[Proto2BridgeMessageSet],
        FieldMetadata(alias="otherMetadata"),
        pydantic.Field(
            alias="otherMetadata", description="Metadata to be passed through from the AnnotationContext API."
        ),
    ] = None
    """
    Metadata to be passed through from the AnnotationContext API.
    """

    oyster_id: typing_extensions.Annotated[
        typing.Optional[GeostoreFeatureIdProto],
        FieldMetadata(alias="oysterId"),
        pydantic.Field(
            alias="oysterId",
            description="The geo oyster_id of the entity, relevant only for locations. Only included if the QRefAnnotator is initialised with include_oyster_id.",
        ),
    ] = None
    """
    The geo oyster_id of the entity, relevant only for locations. Only included if the QRefAnnotator is initialised with include_oyster_id.
    """

    personal_summary_node_child: typing_extensions.Annotated[
        typing.Optional[typing.List["NlpSemanticParsingQRefAnnotation"]],
        FieldMetadata(alias="personalSummaryNodeChild"),
        pydantic.Field(
            alias="personalSummaryNodeChild",
            description='Personal summary nodes are compound entities made up of entities and their attributes, where the entities can be compound too. E.g., "my father\'s mother" can have a summary node annotation of "Mother(Father(Myself))".',
        ),
    ] = None
    """
    Personal summary nodes are compound entities made up of entities and their attributes, where the entities can be compound too. E.g., "my father's mother" can have a summary node annotation of "Mother(Father(Myself))".
    """

    product_line_id: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="productLineId"),
        pydantic.Field(
            alias="productLineId",
            description="The shopping product line id(s) of the annotated /business/shopping_product_line entity.",
        ),
    ] = None
    """
    The shopping product line id(s) of the annotated /business/shopping_product_line entity.
    """

    reference_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="referenceScore"),
        pydantic.Field(
            alias="referenceScore",
            description='The confidence (in [0, 1]) that the annotation is reference that implies another entity. (eg "my hotel" in "navigate to my hotel" is reference to explicit hotel from user hotel reservation).',
        ),
    ] = None
    """
    The confidence (in [0, 1]) that the annotation is reference that implies another entity. (eg "my hotel" in "navigate to my hotel" is reference to explicit hotel from user hotel reservation).
    """

    related_entity: typing_extensions.Annotated[
        typing.Optional[typing.List[NlpSemanticParsingRelatedEntity]],
        FieldMetadata(alias="relatedEntity"),
        pydantic.Field(alias="relatedEntity", description="Mids related to the given entity"),
    ] = None
    """
    Mids related to the given entity
    """

    resolution_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="resolutionScore"),
        pydantic.Field(
            alias="resolutionScore",
            description="The confidence (in [0, 1]) that the annotation was created on an implicit mention (eg my hotel) as opposed to an explicit mention (eg: the westin copley square)",
        ),
    ] = None
    """
    The confidence (in [0, 1]) that the annotation was created on an implicit mention (eg my hotel) as opposed to an explicit mention (eg: the westin copley square)
    """

    source_type_list: typing_extensions.Annotated[
        typing.Optional[CopleySourceTypeList],
        FieldMetadata(alias="sourceTypeList"),
        pydantic.Field(
            alias="sourceTypeList",
            description="If the annotation was created by using personal data, we record the provenance for that data here.",
        ),
    ] = None
    """
    If the annotation was created by using personal data, we record the provenance for that data here.
    """

    sub_cluster: typing_extensions.Annotated[
        typing.Optional[typing.List[NlpSemanticParsingQRefAnnotationSubCluster]],
        FieldMetadata(alias="subCluster"),
        pydantic.Field(alias="subCluster"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(NlpSemanticParsingQRefAnnotation)
