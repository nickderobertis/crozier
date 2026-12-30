

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreRestrictionProtoAutonomousDrivingProductsItem(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    HD_L4 = "HD_L4"
    HD_L2 = "HD_L2"
    ADAS = "ADAS"
    AUTO_DRIVING_EXPERIENCE = "AUTO_DRIVING_EXPERIENCE"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        hd_l4: typing.Callable[[], T_Result],
        hd_l2: typing.Callable[[], T_Result],
        adas: typing.Callable[[], T_Result],
        auto_driving_experience: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreRestrictionProtoAutonomousDrivingProductsItem.UNKNOWN:
            return unknown()
        if self is GeostoreRestrictionProtoAutonomousDrivingProductsItem.HD_L4:
            return hd_l4()
        if self is GeostoreRestrictionProtoAutonomousDrivingProductsItem.HD_L2:
            return hd_l2()
        if self is GeostoreRestrictionProtoAutonomousDrivingProductsItem.ADAS:
            return adas()
        if self is GeostoreRestrictionProtoAutonomousDrivingProductsItem.AUTO_DRIVING_EXPERIENCE:
            return auto_driving_experience()
