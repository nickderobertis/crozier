

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImageMustangShoppingOfferInferredImageTypesItem(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    MERCHANT_IMAGE = "MERCHANT_IMAGE"
    ML_INFERRED_IMAGE = "ML_INFERRED_IMAGE"
    NEARDUP_INFERRED_IMAGE = "NEARDUP_INFERRED_IMAGE"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        merchant_image: typing.Callable[[], T_Result],
        ml_inferred_image: typing.Callable[[], T_Result],
        neardup_inferred_image: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ImageMustangShoppingOfferInferredImageTypesItem.UNKNOWN:
            return unknown()
        if self is ImageMustangShoppingOfferInferredImageTypesItem.MERCHANT_IMAGE:
            return merchant_image()
        if self is ImageMustangShoppingOfferInferredImageTypesItem.ML_INFERRED_IMAGE:
            return ml_inferred_image()
        if self is ImageMustangShoppingOfferInferredImageTypesItem.NEARDUP_INFERRED_IMAGE:
            return neardup_inferred_image()
