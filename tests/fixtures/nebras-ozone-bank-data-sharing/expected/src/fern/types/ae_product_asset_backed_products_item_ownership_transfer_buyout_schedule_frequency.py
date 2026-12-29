

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeProductAssetBackedProductsItemOwnershipTransferBuyoutScheduleFrequency(enum.StrEnum):
    """
    The frequency of the payments made by the customer to buy out the bank's share.
    """

    WEEKLY = "Weekly"
    FORTNIGHTLY = "Fortnightly"
    MONTHLY = "Monthly"
    QUARTERLY = "Quarterly"
    HALF_YEARLY = "HalfYearly"
    ANNUAL = "Annual"
    OTHER = "Other"

    def visit(
        self,
        weekly: typing.Callable[[], T_Result],
        fortnightly: typing.Callable[[], T_Result],
        monthly: typing.Callable[[], T_Result],
        quarterly: typing.Callable[[], T_Result],
        half_yearly: typing.Callable[[], T_Result],
        annual: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeProductAssetBackedProductsItemOwnershipTransferBuyoutScheduleFrequency.WEEKLY:
            return weekly()
        if self is AeProductAssetBackedProductsItemOwnershipTransferBuyoutScheduleFrequency.FORTNIGHTLY:
            return fortnightly()
        if self is AeProductAssetBackedProductsItemOwnershipTransferBuyoutScheduleFrequency.MONTHLY:
            return monthly()
        if self is AeProductAssetBackedProductsItemOwnershipTransferBuyoutScheduleFrequency.QUARTERLY:
            return quarterly()
        if self is AeProductAssetBackedProductsItemOwnershipTransferBuyoutScheduleFrequency.HALF_YEARLY:
            return half_yearly()
        if self is AeProductAssetBackedProductsItemOwnershipTransferBuyoutScheduleFrequency.ANNUAL:
            return annual()
        if self is AeProductAssetBackedProductsItemOwnershipTransferBuyoutScheduleFrequency.OTHER:
            return other()
