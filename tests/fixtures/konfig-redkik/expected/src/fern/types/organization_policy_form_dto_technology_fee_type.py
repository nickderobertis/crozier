

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OrganizationPolicyFormDtoTechnologyFeeType(enum.StrEnum):
    PERCENT = "PERCENT"
    FLAT_FEE = "FLAT_FEE"

    def visit(self, percent: typing.Callable[[], T_Result], flat_fee: typing.Callable[[], T_Result]) -> T_Result:
        if self is OrganizationPolicyFormDtoTechnologyFeeType.PERCENT:
            return percent()
        if self is OrganizationPolicyFormDtoTechnologyFeeType.FLAT_FEE:
            return flat_fee()
