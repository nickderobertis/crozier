

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_shopping_shopping_attachment_product import QualityShoppingShoppingAttachmentProduct


class QualityShoppingShoppingAttachment(UniversalBaseModel):
    """
    This proto is a lightweight version of ShoppingAnnotation in docjoin attachment. We're doing a deep copy of protos defined in ShoppingAnnotation so that we can control individual fields that will sit in Muppet. Data here will be used for scoring organic shopping web results and previews. Many shopping related signals, e.g., product review score, are also served from this attachment. DEPRECATED: Please use UDR (go/udr) instead.
    """

    dataset_model_article_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="datasetModelArticleScore"),
        pydantic.Field(
            alias="datasetModelArticleScore",
            description="Score from the blockbert article classifier model. go/article-understanding-project",
        ),
    ] = None
    """
    Score from the blockbert article classifier model. go/article-understanding-project
    """

    dataset_model_buying_guide_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="datasetModelBuyingGuideScore"),
        pydantic.Field(alias="datasetModelBuyingGuideScore"),
    ] = None
    dataset_model_forum_list_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="datasetModelForumListScore"),
        pydantic.Field(
            alias="datasetModelForumListScore",
            description="From forum and qna confidence score * 100, http://go/sdu-ugc-page-intro",
        ),
    ] = None
    """
    From forum and qna confidence score * 100, http://go/sdu-ugc-page-intro
    """

    dataset_model_forum_single_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="datasetModelForumSingleScore"),
        pydantic.Field(alias="datasetModelForumSingleScore"),
    ] = None
    dataset_model_in_store_only_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="datasetModelInStoreOnlyScore"),
        pydantic.Field(alias="datasetModelInStoreOnlyScore"),
    ] = None
    dataset_model_indirect_availability_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="datasetModelIndirectAvailabilityScore"),
        pydantic.Field(alias="datasetModelIndirectAvailabilityScore"),
    ] = None
    dataset_model_multi_product_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="datasetModelMultiProductScore"),
        pydantic.Field(
            alias="datasetModelMultiProductScore",
            description="From indexing.ml.PageType.confidence * 100 (DatasetModelAnnotation in cdoc) go/sdu-shopping-page-intro",
        ),
    ] = None
    """
    From indexing.ml.PageType.confidence * 100 (DatasetModelAnnotation in cdoc) go/sdu-shopping-page-intro
    """

    dataset_model_product_comparison_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="datasetModelProductComparisonScore"),
        pydantic.Field(alias="datasetModelProductComparisonScore"),
    ] = None
    dataset_model_product_review_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="datasetModelProductReviewScore"),
        pydantic.Field(alias="datasetModelProductReviewScore"),
    ] = None
    dataset_model_product_topn_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="datasetModelProductTopnScore"),
        pydantic.Field(alias="datasetModelProductTopnScore"),
    ] = None
    dataset_model_qna_list_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="datasetModelQnaListScore"),
        pydantic.Field(alias="datasetModelQnaListScore"),
    ] = None
    dataset_model_qna_single_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="datasetModelQnaSingleScore"),
        pydantic.Field(alias="datasetModelQnaSingleScore"),
    ] = None
    dataset_model_single_product_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="datasetModelSingleProductScore"),
        pydantic.Field(alias="datasetModelSingleProductScore"),
    ] = None
    dataset_model_sold_out_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="datasetModelSoldOutScore"),
        pydantic.Field(alias="datasetModelSoldOutScore"),
    ] = None
    expired_shopping_page_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="expiredShoppingPageScore"),
        pydantic.Field(
            alias="expiredShoppingPageScore",
            description="From indexing.badpages.CollapserInfo.expired_shopping_page_score * 100",
        ),
    ] = None
    """
    From indexing.badpages.CollapserInfo.expired_shopping_page_score * 100
    """

    multi_product_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="multiProductScore"),
        pydantic.Field(
            alias="multiProductScore",
            description="From MagicPageTypeAnnotation.multiplicity.confidence_score * 100 Deprecated as of July 2020 when dataset_model_multi_product_score and dataset_model_single_product_score were added.",
        ),
    ] = None
    """
    From MagicPageTypeAnnotation.multiplicity.confidence_score * 100 Deprecated as of July 2020 when dataset_model_multi_product_score and dataset_model_single_product_score were added.
    """

    product: typing.Optional[typing.List[QualityShoppingShoppingAttachmentProduct]] = None
    shopping_site_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="shoppingSiteScore"),
        pydantic.Field(alias="shoppingSiteScore", description="From ShoppingSiteClassifier.score * 100"),
    ] = None
    """
    From ShoppingSiteClassifier.score * 100
    """

    shopping_site_score_shopfab: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="shoppingSiteScoreShopfab"),
        pydantic.Field(alias="shoppingSiteScoreShopfab", description="From ShoppingSiteClassifierShopfab.score * 100"),
    ] = None
    """
    From ShoppingSiteClassifierShopfab.score * 100
    """

    single_product_score: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="singleProductScore"), pydantic.Field(alias="singleProductScore")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
