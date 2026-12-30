

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LeaveTypeCarriedForward(enum.StrEnum):
    """
    Whether unused leave can be carried forward
    """

    YES = "Yes"
    NO = "No"

    def visit(self, yes: typing.Callable[[], T_Result], no: typing.Callable[[], T_Result]) -> T_Result:
        if self is LeaveTypeCarriedForward.YES:
            return yes()
        if self is LeaveTypeCarriedForward.NO:
            return no()
