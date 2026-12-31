

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OrganizationPolicyTechnologyFeeType(enum.StrEnum):
    """
    Technology Fee type, PERCENT or FLAT_FEE
    """

    PERCENT = "PERCENT"
    FLAT_FEE = "FLAT_FEE"

    def visit(self, percent: typing.Callable[[], T_Result], flat_fee: typing.Callable[[], T_Result]) -> T_Result:
        if self is OrganizationPolicyTechnologyFeeType.PERCENT:
            return percent()
        if self is OrganizationPolicyTechnologyFeeType.FLAT_FEE:
            return flat_fee()
