

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssetAssetCategory(enum.StrEnum):
    """
    The category of asset
    """

    BANK_SAVINGS = "BANK_SAVINGS"
    REAL_ESTATE = "REAL_ESTATE"
    COMPANY = "COMPANY"
    VEHICLE = "VEHICLE"
    OTHER = "OTHER"

    def visit(
        self,
        bank_savings: typing.Callable[[], T_Result],
        real_estate: typing.Callable[[], T_Result],
        company: typing.Callable[[], T_Result],
        vehicle: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssetAssetCategory.BANK_SAVINGS:
            return bank_savings()
        if self is AssetAssetCategory.REAL_ESTATE:
            return real_estate()
        if self is AssetAssetCategory.COMPANY:
            return company()
        if self is AssetAssetCategory.VEHICLE:
            return vehicle()
        if self is AssetAssetCategory.OTHER:
            return other()
