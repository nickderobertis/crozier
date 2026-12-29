

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeProductAssetBackedProductsItemOwnershipTransferMethod(enum.StrEnum):
    """
    The event that triggers the ownership transfer event.
    """

    END_OF_LEASE = "EndOfLease"
    BUYOUTS = "Buyouts"

    def visit(self, end_of_lease: typing.Callable[[], T_Result], buyouts: typing.Callable[[], T_Result]) -> T_Result:
        if self is AeProductAssetBackedProductsItemOwnershipTransferMethod.END_OF_LEASE:
            return end_of_lease()
        if self is AeProductAssetBackedProductsItemOwnershipTransferMethod.BUYOUTS:
            return buyouts()
