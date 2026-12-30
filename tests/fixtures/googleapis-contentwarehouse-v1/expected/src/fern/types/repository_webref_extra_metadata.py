

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .maps_quality_special_words_proto import MapsQualitySpecialWordsProto
from .proto2bridge_message_set import Proto2BridgeMessageSet
from .repository_webref_book_edition_metadata import RepositoryWebrefBookEditionMetadata
from .repository_webref_category_info import RepositoryWebrefCategoryInfo
from .repository_webref_cluster_metadata import RepositoryWebrefClusterMetadata
from .repository_webref_display_info import RepositoryWebrefDisplayInfo
from .repository_webref_entity_scores import RepositoryWebrefEntityScores
from .repository_webref_extra_metadata_special_entity_type import RepositoryWebrefExtraMetadataSpecialEntityType
from .repository_webref_geo_metadata_proto import RepositoryWebrefGeoMetadataProto
from .repository_webref_kc_attribute_metadata import RepositoryWebrefKcAttributeMetadata
from .repository_webref_latent_entities import RepositoryWebrefLatentEntities
from .repository_webref_mdvc_metadata import RepositoryWebrefMdvcMetadata
from .repository_webref_product_metadata import RepositoryWebrefProductMetadata
from .repository_webref_support_transfer_rule import RepositoryWebrefSupportTransferRule
from .repository_webref_webref_entity_id import RepositoryWebrefWebrefEntityId


class RepositoryWebrefExtraMetadata(UniversalBaseModel):
    """
    Additional metadata about the entity, that can be derived from the "raw data" (composite doc, domain specific data...), or come from other sources. Next available tag is 35.
    """

    book_edition_metadata: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefBookEditionMetadata]],
        FieldMetadata(alias="bookEditionMetadata"),
        pydantic.Field(
            alias="bookEditionMetadata",
            description="For a book entity, store its book editions metadata. Used by Juggernaut to do /book/book_edition recon, see ariane/265006. This field is used by Juggernaut only.",
        ),
    ] = None
    """
    For a book entity, store its book editions metadata. Used by Juggernaut to do /book/book_edition recon, see ariane/265006. This field is used by Juggernaut only.
    """

    category_info: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefCategoryInfo],
        FieldMetadata(alias="categoryInfo"),
        pydantic.Field(alias="categoryInfo", description="Information about category types of the entity."),
    ] = None
    """
    Information about category types of the entity.
    """

    cluster_metadata: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefClusterMetadata],
        FieldMetadata(alias="clusterMetadata"),
        pydantic.Field(alias="clusterMetadata", description="Metadata about clusters."),
    ] = None
    """
    Metadata about clusters.
    """

    display_info: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefDisplayInfo],
        FieldMetadata(alias="displayInfo"),
        pydantic.Field(alias="displayInfo", description="Information for displaying the entity in applications."),
    ] = None
    """
    Information for displaying the entity in applications.
    """

    entity_scores: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefEntityScores],
        FieldMetadata(alias="entityScores"),
        pydantic.Field(alias="entityScores", description="Additional scores for the entity."),
    ] = None
    """
    Additional scores for the entity.
    """

    equivalent_entity_id: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefWebrefEntityId]],
        FieldMetadata(alias="equivalentEntityId"),
        pydantic.Field(
            alias="equivalentEntityId",
            description="An entity in KG that represents the same (or equivalent) entity in the real world. In particular, this is used for mid-forwarding: when de-duping entities in KG, the old ids represent the exact same entity as the one they were merged with. So when we see one id in the query and the other in a document, they are treated as the same entity.",
        ),
    ] = None
    """
    An entity in KG that represents the same (or equivalent) entity in the real world. In particular, this is used for mid-forwarding: when de-duping entities in KG, the old ids represent the exact same entity as the one they were merged with. So when we see one id in the query and the other in a document, they are treated as the same entity.
    """

    geo_metadata: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefGeoMetadataProto],
        FieldMetadata(alias="geoMetadata"),
        pydantic.Field(alias="geoMetadata", description="Geo-specific entity metadata."),
    ] = None
    """
    Geo-specific entity metadata.
    """

    kc_attribute_metadata: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefKcAttributeMetadata],
        FieldMetadata(alias="kcAttributeMetadata"),
        pydantic.Field(
            alias="kcAttributeMetadata",
            description="Metadata related to KC attributes and Question & Answer triggering.",
        ),
    ] = None
    """
    Metadata related to KC attributes and Question & Answer triggering.
    """

    latent_entities: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefLatentEntities],
        FieldMetadata(alias="latentEntities"),
        pydantic.Field(
            alias="latentEntities",
            description='A list of entities that are latent given this entity. For example, "Lionel Messi" can have the latent entity "FC Barcelona". The latent entity links are materialized in an offline pipeline using r/w/scripts/latent_entities/latent-entities.pq. For more information, see go/latent-entities.',
        ),
    ] = None
    """
    A list of entities that are latent given this entity. For example, "Lionel Messi" can have the latent entity "FC Barcelona". The latent entity links are materialized in an offline pipeline using r/w/scripts/latent_entities/latent-entities.pq. For more information, see go/latent-entities.
    """

    mdvc_metadata: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefMdvcMetadata],
        FieldMetadata(alias="mdvcMetadata"),
        pydantic.Field(alias="mdvcMetadata", description="Metadata about MDVC."),
    ] = None
    """
    Metadata about MDVC.
    """

    other_metadata: typing_extensions.Annotated[
        typing.Optional[Proto2BridgeMessageSet],
        FieldMetadata(alias="otherMetadata"),
        pydantic.Field(alias="otherMetadata", description="Other metadata."),
    ] = None
    """
    Other metadata.
    """

    primary_recording: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="primaryRecording"),
        pydantic.Field(
            alias="primaryRecording",
            description="The primary recording mid of a recording cluster entity. Used by Juggernaut to do /music/recording recon, see b/139901317. The primary recording is unique to a recording cluster. This field is used by Juggernaut only.",
        ),
    ] = None
    """
    The primary recording mid of a recording cluster entity. Used by Juggernaut to do /music/recording recon, see b/139901317. The primary recording is unique to a recording cluster. This field is used by Juggernaut only.
    """

    product_metadata: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefProductMetadata],
        FieldMetadata(alias="productMetadata"),
        pydantic.Field(
            alias="productMetadata",
            description="Products-specific entity metadata. Only available in QrefMetadata output.",
        ),
    ] = None
    """
    Products-specific entity metadata. Only available in QrefMetadata output.
    """

    special_entity_type: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefExtraMetadataSpecialEntityType],
        FieldMetadata(alias="specialEntityType"),
        pydantic.Field(
            alias="specialEntityType",
            description="# LINT.ThenChange( //depot/google3/repository/webref/evaluation/query/metrics/util.cc)",
        ),
    ] = None
    """
    # LINT.ThenChange( //depot/google3/repository/webref/evaluation/query/metrics/util.cc)
    """

    special_word: typing_extensions.Annotated[
        typing.Optional[typing.List[MapsQualitySpecialWordsProto]],
        FieldMetadata(alias="specialWord"),
        pydantic.Field(alias="specialWord"),
    ] = None
    support_transfer_rules: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefSupportTransferRule]],
        FieldMetadata(alias="supportTransferRules"),
        pydantic.Field(
            alias="supportTransferRules", description="Metadata about support transfer rules defined for this entity."
        ),
    ] = None
    """
    Metadata about support transfer rules defined for this entity.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(RepositoryWebrefExtraMetadata)
