

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LeaveTypeLeaveAccrue(enum.StrEnum):
    """
    Whether leave accrues over time
    """

    YES = "Yes"
    NO = "No"

    def visit(self, yes: typing.Callable[[], T_Result], no: typing.Callable[[], T_Result]) -> T_Result:
        if self is LeaveTypeLeaveAccrue.YES:
            return yes()
        if self is LeaveTypeLeaveAccrue.NO:
            return no()
