

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeProductAssetBackedProductsItemOwnershipTransferType(enum.StrEnum):
    """
    Method of ownership transfer.
    """

    GIFT = "Gift"
    TOKEN_PURCHASE = "TokenPurchase"
    GRADUAL = "Gradual"
    SEPARATE_SALE_CONTRACT = "SeparateSaleContract"

    def visit(
        self,
        gift: typing.Callable[[], T_Result],
        token_purchase: typing.Callable[[], T_Result],
        gradual: typing.Callable[[], T_Result],
        separate_sale_contract: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeProductAssetBackedProductsItemOwnershipTransferType.GIFT:
            return gift()
        if self is AeProductAssetBackedProductsItemOwnershipTransferType.TOKEN_PURCHASE:
            return token_purchase()
        if self is AeProductAssetBackedProductsItemOwnershipTransferType.GRADUAL:
            return gradual()
        if self is AeProductAssetBackedProductsItemOwnershipTransferType.SEPARATE_SALE_CONTRACT:
            return separate_sale_contract()
