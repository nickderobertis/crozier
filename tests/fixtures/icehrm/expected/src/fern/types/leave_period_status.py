

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LeavePeriodStatus(enum.StrEnum):
    """
    Period status
    """

    ACTIVE = "Active"
    INACTIVE = "Inactive"

    def visit(self, active: typing.Callable[[], T_Result], inactive: typing.Callable[[], T_Result]) -> T_Result:
        if self is LeavePeriodStatus.ACTIVE:
            return active()
        if self is LeavePeriodStatus.INACTIVE:
            return inactive()
