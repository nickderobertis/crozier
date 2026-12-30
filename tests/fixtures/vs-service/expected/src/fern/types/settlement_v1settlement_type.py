

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SettlementV1SettlementType(enum.StrEnum):
    SETTLEMENT_TYPE_UNSPECIFIED = "SETTLEMENT_TYPE_UNSPECIFIED"
    CAMP = "CAMP"
    VILLAGE = "VILLAGE"
    TOWNSHIP = "TOWNSHIP"
    CITY = "CITY"
    PROVINCE = "PROVINCE"

    def visit(
        self,
        settlement_type_unspecified: typing.Callable[[], T_Result],
        camp: typing.Callable[[], T_Result],
        village: typing.Callable[[], T_Result],
        township: typing.Callable[[], T_Result],
        city: typing.Callable[[], T_Result],
        province: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SettlementV1SettlementType.SETTLEMENT_TYPE_UNSPECIFIED:
            return settlement_type_unspecified()
        if self is SettlementV1SettlementType.CAMP:
            return camp()
        if self is SettlementV1SettlementType.VILLAGE:
            return village()
        if self is SettlementV1SettlementType.TOWNSHIP:
            return township()
        if self is SettlementV1SettlementType.CITY:
            return city()
        if self is SettlementV1SettlementType.PROVINCE:
            return province()
