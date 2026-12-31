

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OrganizationPolicyFormDtoBookingFeeType(enum.StrEnum):
    PERCENT = "PERCENT"
    FLAT_FEE = "FLAT_FEE"

    def visit(self, percent: typing.Callable[[], T_Result], flat_fee: typing.Callable[[], T_Result]) -> T_Result:
        if self is OrganizationPolicyFormDtoBookingFeeType.PERCENT:
            return percent()
        if self is OrganizationPolicyFormDtoBookingFeeType.FLAT_FEE:
            return flat_fee()
