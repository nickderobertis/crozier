

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OrganizationPolicyBookingFeeType(enum.StrEnum):
    """
    Booking Fee type, PERCENT or FLAT_FEE
    """

    PERCENT = "PERCENT"
    FLAT_FEE = "FLAT_FEE"

    def visit(self, percent: typing.Callable[[], T_Result], flat_fee: typing.Callable[[], T_Result]) -> T_Result:
        if self is OrganizationPolicyBookingFeeType.PERCENT:
            return percent()
        if self is OrganizationPolicyBookingFeeType.FLAT_FEE:
            return flat_fee()
