

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ShoppingWebentityShoppingAnnotationProductImageProductImageType(enum.StrEnum):
    PRODUCT_IMAGE_TYPE_UNKNOWN = "PRODUCT_IMAGE_TYPE_UNKNOWN"
    PRODUCT_IMAGE_GPC = "PRODUCT_IMAGE_GPC"
    PRODUCT_IMAGE_TYPE_MULTIBANG_ENTITY_INFERRED = "PRODUCT_IMAGE_TYPE_MULTIBANG_ENTITY_INFERRED"

    def visit(
        self,
        product_image_type_unknown: typing.Callable[[], T_Result],
        product_image_gpc: typing.Callable[[], T_Result],
        product_image_type_multibang_entity_inferred: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ShoppingWebentityShoppingAnnotationProductImageProductImageType.PRODUCT_IMAGE_TYPE_UNKNOWN:
            return product_image_type_unknown()
        if self is ShoppingWebentityShoppingAnnotationProductImageProductImageType.PRODUCT_IMAGE_GPC:
            return product_image_gpc()
        if (
            self
            is ShoppingWebentityShoppingAnnotationProductImageProductImageType.PRODUCT_IMAGE_TYPE_MULTIBANG_ENTITY_INFERRED
        ):
            return product_image_type_multibang_entity_inferred()
