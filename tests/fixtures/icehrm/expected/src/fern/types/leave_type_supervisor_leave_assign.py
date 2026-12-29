

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LeaveTypeSupervisorLeaveAssign(enum.StrEnum):
    """
    Whether supervisor can assign this leave type
    """

    YES = "Yes"
    NO = "No"

    def visit(self, yes: typing.Callable[[], T_Result], no: typing.Callable[[], T_Result]) -> T_Result:
        if self is LeaveTypeSupervisorLeaveAssign.YES:
            return yes()
        if self is LeaveTypeSupervisorLeaveAssign.NO:
            return no()
