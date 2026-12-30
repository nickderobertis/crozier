

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreParkingAllowanceProtoAllowanceType(enum.StrEnum):
    """
    The type of parking for this allowance. Allowance details only apply to the type of parking specified.
    """

    STANDARD = "STANDARD"
    VALET = "VALET"
    PERMIT = "PERMIT"
    PICKUP_GOODS = "PICKUP_GOODS"
    PICKUP_PASSENGERS = "PICKUP_PASSENGERS"

    def visit(
        self,
        standard: typing.Callable[[], T_Result],
        valet: typing.Callable[[], T_Result],
        permit: typing.Callable[[], T_Result],
        pickup_goods: typing.Callable[[], T_Result],
        pickup_passengers: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreParkingAllowanceProtoAllowanceType.STANDARD:
            return standard()
        if self is GeostoreParkingAllowanceProtoAllowanceType.VALET:
            return valet()
        if self is GeostoreParkingAllowanceProtoAllowanceType.PERMIT:
            return permit()
        if self is GeostoreParkingAllowanceProtoAllowanceType.PICKUP_GOODS:
            return pickup_goods()
        if self is GeostoreParkingAllowanceProtoAllowanceType.PICKUP_PASSENGERS:
            return pickup_passengers()
