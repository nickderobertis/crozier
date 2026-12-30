

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LeaveTypeApplyBeyondCurrent(enum.StrEnum):
    """
    Allow applying beyond current entitlement
    """

    YES = "Yes"
    NO = "No"

    def visit(self, yes: typing.Callable[[], T_Result], no: typing.Callable[[], T_Result]) -> T_Result:
        if self is LeaveTypeApplyBeyondCurrent.YES:
            return yes()
        if self is LeaveTypeApplyBeyondCurrent.NO:
            return no()
