

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnterpriseTopazSidekickPersonAffinityLevel(enum.StrEnum):
    """
    The level of affinity this person has with the requesting user.
    """

    UNKNOWN = "UNKNOWN"
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        low: typing.Callable[[], T_Result],
        medium: typing.Callable[[], T_Result],
        high: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EnterpriseTopazSidekickPersonAffinityLevel.UNKNOWN:
            return unknown()
        if self is EnterpriseTopazSidekickPersonAffinityLevel.LOW:
            return low()
        if self is EnterpriseTopazSidekickPersonAffinityLevel.MEDIUM:
            return medium()
        if self is EnterpriseTopazSidekickPersonAffinityLevel.HIGH:
            return high()
