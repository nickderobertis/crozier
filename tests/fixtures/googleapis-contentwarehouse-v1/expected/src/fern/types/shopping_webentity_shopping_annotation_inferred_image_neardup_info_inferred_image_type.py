

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ShoppingWebentityShoppingAnnotationInferredImageNeardupInfoInferredImageType(enum.StrEnum):
    INFERRED_IMAGE_TYPE_UNKNOWN = "INFERRED_IMAGE_TYPE_UNKNOWN"
    INFERRED_IMAGE_TYPE_NEARDUP_STARBURST_V3 = "INFERRED_IMAGE_TYPE_NEARDUP_STARBURST_V3"
    INFERRED_IMAGE_TYPE_STRIDE_EXTRACTION = "INFERRED_IMAGE_TYPE_STRIDE_EXTRACTION"
    INFERRED_IMAGE_TYPE_CRAWLED_OFFER_DUPLICATE = "INFERRED_IMAGE_TYPE_CRAWLED_OFFER_DUPLICATE"
    INFERRED_IMAGE_TYPE_NEARDUP_FOR_INFERRED_IMAGES = "INFERRED_IMAGE_TYPE_NEARDUP_FOR_INFERRED_IMAGES"
    INFERRED_IMAGE_TYPE_OTHER_ML_MATCHED_IMAGES = "INFERRED_IMAGE_TYPE_OTHER_ML_MATCHED_IMAGES"
    INFERRED_IMAGE_TYPE_PRODUCT_BLOCKS = "INFERRED_IMAGE_TYPE_PRODUCT_BLOCKS"
    INFERRED_IMAGE_TYPE_SCHEMA_DOT_ORG = "INFERRED_IMAGE_TYPE_SCHEMA_DOT_ORG"
    INFERRED_IMAGE_TYPE_CRAWZALL = "INFERRED_IMAGE_TYPE_CRAWZALL"
    INFERRED_IMAGE_TYPE_OPEN_GRAPH = "INFERRED_IMAGE_TYPE_OPEN_GRAPH"
    INFERRED_IMAGE_TYPE_NEARDUP_STARBURST_V5 = "INFERRED_IMAGE_TYPE_NEARDUP_STARBURST_V5"
    INFERRED_IMAGE_TYPE_ANCHOR_IMAGE = "INFERRED_IMAGE_TYPE_ANCHOR_IMAGE"

    def visit(
        self,
        inferred_image_type_unknown: typing.Callable[[], T_Result],
        inferred_image_type_neardup_starburst_v3: typing.Callable[[], T_Result],
        inferred_image_type_stride_extraction: typing.Callable[[], T_Result],
        inferred_image_type_crawled_offer_duplicate: typing.Callable[[], T_Result],
        inferred_image_type_neardup_for_inferred_images: typing.Callable[[], T_Result],
        inferred_image_type_other_ml_matched_images: typing.Callable[[], T_Result],
        inferred_image_type_product_blocks: typing.Callable[[], T_Result],
        inferred_image_type_schema_dot_org: typing.Callable[[], T_Result],
        inferred_image_type_crawzall: typing.Callable[[], T_Result],
        inferred_image_type_open_graph: typing.Callable[[], T_Result],
        inferred_image_type_neardup_starburst_v5: typing.Callable[[], T_Result],
        inferred_image_type_anchor_image: typing.Callable[[], T_Result],
    ) -> T_Result:
        if (
            self
            is ShoppingWebentityShoppingAnnotationInferredImageNeardupInfoInferredImageType.INFERRED_IMAGE_TYPE_UNKNOWN
        ):
            return inferred_image_type_unknown()
        if (
            self
            is ShoppingWebentityShoppingAnnotationInferredImageNeardupInfoInferredImageType.INFERRED_IMAGE_TYPE_NEARDUP_STARBURST_V3
        ):
            return inferred_image_type_neardup_starburst_v3()
        if (
            self
            is ShoppingWebentityShoppingAnnotationInferredImageNeardupInfoInferredImageType.INFERRED_IMAGE_TYPE_STRIDE_EXTRACTION
        ):
            return inferred_image_type_stride_extraction()
        if (
            self
            is ShoppingWebentityShoppingAnnotationInferredImageNeardupInfoInferredImageType.INFERRED_IMAGE_TYPE_CRAWLED_OFFER_DUPLICATE
        ):
            return inferred_image_type_crawled_offer_duplicate()
        if (
            self
            is ShoppingWebentityShoppingAnnotationInferredImageNeardupInfoInferredImageType.INFERRED_IMAGE_TYPE_NEARDUP_FOR_INFERRED_IMAGES
        ):
            return inferred_image_type_neardup_for_inferred_images()
        if (
            self
            is ShoppingWebentityShoppingAnnotationInferredImageNeardupInfoInferredImageType.INFERRED_IMAGE_TYPE_OTHER_ML_MATCHED_IMAGES
        ):
            return inferred_image_type_other_ml_matched_images()
        if (
            self
            is ShoppingWebentityShoppingAnnotationInferredImageNeardupInfoInferredImageType.INFERRED_IMAGE_TYPE_PRODUCT_BLOCKS
        ):
            return inferred_image_type_product_blocks()
        if (
            self
            is ShoppingWebentityShoppingAnnotationInferredImageNeardupInfoInferredImageType.INFERRED_IMAGE_TYPE_SCHEMA_DOT_ORG
        ):
            return inferred_image_type_schema_dot_org()
        if (
            self
            is ShoppingWebentityShoppingAnnotationInferredImageNeardupInfoInferredImageType.INFERRED_IMAGE_TYPE_CRAWZALL
        ):
            return inferred_image_type_crawzall()
        if (
            self
            is ShoppingWebentityShoppingAnnotationInferredImageNeardupInfoInferredImageType.INFERRED_IMAGE_TYPE_OPEN_GRAPH
        ):
            return inferred_image_type_open_graph()
        if (
            self
            is ShoppingWebentityShoppingAnnotationInferredImageNeardupInfoInferredImageType.INFERRED_IMAGE_TYPE_NEARDUP_STARBURST_V5
        ):
            return inferred_image_type_neardup_starburst_v5()
        if (
            self
            is ShoppingWebentityShoppingAnnotationInferredImageNeardupInfoInferredImageType.INFERRED_IMAGE_TYPE_ANCHOR_IMAGE
        ):
            return inferred_image_type_anchor_image()
