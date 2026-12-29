

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EmployeeStatus(enum.StrEnum):
    ACTIVE = "Active"
    TERMINATED = "Terminated"

    def visit(self, active: typing.Callable[[], T_Result], terminated: typing.Callable[[], T_Result]) -> T_Result:
        if self is EmployeeStatus.ACTIVE:
            return active()
        if self is EmployeeStatus.TERMINATED:
            return terminated()
