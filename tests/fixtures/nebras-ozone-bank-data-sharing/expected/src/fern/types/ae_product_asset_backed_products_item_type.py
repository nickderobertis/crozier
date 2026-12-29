

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeProductAssetBackedProductsItemType(enum.StrEnum):
    """
    Defines how the financed asset is treated as security. Use `Collateral`` when the asset is owned by the customer and pledged as security. Use `OwnershipTransfer`` when the asset is owned by the bank and will be transferred to the customer under Islamic finance structures at the end of the finance.
    """

    COLLATERAL = "Collateral"
    OWNERSHIP_TRANSFER = "OwnershipTransfer"

    def visit(
        self, collateral: typing.Callable[[], T_Result], ownership_transfer: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is AeProductAssetBackedProductsItemType.COLLATERAL:
            return collateral()
        if self is AeProductAssetBackedProductsItemType.OWNERSHIP_TRANSFER:
            return ownership_transfer()
