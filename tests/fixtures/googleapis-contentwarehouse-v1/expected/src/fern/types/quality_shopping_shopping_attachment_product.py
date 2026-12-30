

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_rankembed_mustang_mustang_rank_embed_info import QualityRankembedMustangMustangRankEmbedInfo
from .quality_shopping_shopping_attachment_locale import QualityShoppingShoppingAttachmentLocale
from .quality_shopping_shopping_attachment_moka_facet_value import QualityShoppingShoppingAttachmentMokaFacetValue
from .quality_shopping_shopping_attachment_offer import QualityShoppingShoppingAttachmentOffer
from .quality_shopping_shopping_attachment_p_block import QualityShoppingShoppingAttachmentPBlock
from .quality_shopping_shopping_attachment_product_outlink_domain_relationship import (
    QualityShoppingShoppingAttachmentProductOutlinkDomainRelationship,
)
from .shopping_webentity_shopping_annotation_product_image import ShoppingWebentityShoppingAnnotationProductImage
from .shopping_webentity_shopping_annotation_product_rating import ShoppingWebentityShoppingAnnotationProductRating


class QualityShoppingShoppingAttachmentProduct(UniversalBaseModel):
    aggregate_rating: typing_extensions.Annotated[
        typing.Optional[ShoppingWebentityShoppingAnnotationProductRating],
        FieldMetadata(alias="aggregateRating"),
        pydantic.Field(alias="aggregateRating"),
    ] = None
    brand_entity_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="brandEntityId"), pydantic.Field(alias="brandEntityId")
    ] = None
    catalog_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="catalogId"), pydantic.Field(alias="catalogId")
    ] = None
    global_product_cluster_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="globalProductClusterId"),
        pydantic.Field(alias="globalProductClusterId"),
    ] = None
    images: typing.Optional[typing.List[ShoppingWebentityShoppingAnnotationProductImage]] = None
    locale: typing.Optional[QualityShoppingShoppingAttachmentLocale] = None
    moka_facet: typing_extensions.Annotated[
        typing.Optional[typing.List[QualityShoppingShoppingAttachmentMokaFacetValue]],
        FieldMetadata(alias="mokaFacet"),
        pydantic.Field(alias="mokaFacet"),
    ] = None
    non_displayable_description: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nonDisplayableDescription"),
        pydantic.Field(alias="nonDisplayableDescription"),
    ] = None
    non_displayable_title: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="nonDisplayableTitle"), pydantic.Field(alias="nonDisplayableTitle")
    ] = None
    offer: typing.Optional[QualityShoppingShoppingAttachmentOffer] = None
    outlink_domain_relationship: typing_extensions.Annotated[
        typing.Optional[QualityShoppingShoppingAttachmentProductOutlinkDomainRelationship],
        FieldMetadata(alias="outlinkDomainRelationship"),
        pydantic.Field(
            alias="outlinkDomainRelationship",
            description="Whether an outlink points to the same domain or off-domain. Only added if the relationship is known, and the Offer has ref_type of OUTLINK.",
        ),
    ] = None
    """
    Whether an outlink points to the same domain or off-domain. Only added if the relationship is known, and the Offer has ref_type of OUTLINK.
    """

    pblock: typing.Optional[QualityShoppingShoppingAttachmentPBlock] = pydantic.Field(default=None)
    """
    Client needs to make decision on which field to use when both non_displayable_title and pblock.final_title are present.
    """

    product_browseonomy_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="productBrowseonomyIds"),
        pydantic.Field(
            alias="productBrowseonomyIds",
            description="Product level Browseonomy ids from shopping_annotation.product.browseonomy.",
        ),
    ] = None
    """
    Product level Browseonomy ids from shopping_annotation.product.browseonomy.
    """

    product_cluster_mid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="productClusterMid"), pydantic.Field(alias="productClusterMid")
    ] = None
    relevance_embedding: typing_extensions.Annotated[
        typing.Optional[typing.List[QualityRankembedMustangMustangRankEmbedInfo]],
        FieldMetadata(alias="relevanceEmbedding"),
        pydantic.Field(alias="relevanceEmbedding", description="Relevance embedding from ShoppingAnnotation.Product"),
    ] = None
    """
    Relevance embedding from ShoppingAnnotation.Product
    """

    weak_global_product_cluster_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="weakGlobalProductClusterId"),
        pydantic.Field(
            alias="weakGlobalProductClusterId",
            description="Matched/Inferred weak product identity - set only if the global_product_cluster_id is missing",
        ),
    ] = None
    """
    Matched/Inferred weak product identity - set only if the global_product_cluster_id is missing
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
