

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PlanStatus(enum.StrEnum):
    """
    The status of the plan for the current account
    """

    TRIAL = "trial"
    ACTIVE = "active"
    INACTIVE = "inactive"

    def visit(
        self,
        trial: typing.Callable[[], T_Result],
        active: typing.Callable[[], T_Result],
        inactive: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PlanStatus.TRIAL:
            return trial()
        if self is PlanStatus.ACTIVE:
            return active()
        if self is PlanStatus.INACTIVE:
            return inactive()
