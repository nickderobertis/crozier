

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnterpriseTopazSidekickRankingParamsType(enum.StrEnum):
    """
    The packing type of this object.
    """

    FIXED = "FIXED"
    FLEXIBLE = "FLEXIBLE"

    def visit(self, fixed: typing.Callable[[], T_Result], flexible: typing.Callable[[], T_Result]) -> T_Result:
        if self is EnterpriseTopazSidekickRankingParamsType.FIXED:
            return fixed()
        if self is EnterpriseTopazSidekickRankingParamsType.FLEXIBLE:
            return flexible()
