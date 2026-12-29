

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LeaveTypeEmployeeCanApply(enum.StrEnum):
    """
    Whether employee can apply for this leave type
    """

    YES = "Yes"
    NO = "No"

    def visit(self, yes: typing.Callable[[], T_Result], no: typing.Callable[[], T_Result]) -> T_Result:
        if self is LeaveTypeEmployeeCanApply.YES:
            return yes()
        if self is LeaveTypeEmployeeCanApply.NO:
            return no()
