

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PayrollBackupSection(enum.StrEnum):
    SALARY = "salary"
    PAYROLL = "payroll"

    def visit(self, salary: typing.Callable[[], T_Result], payroll: typing.Callable[[], T_Result]) -> T_Result:
        if self is PayrollBackupSection.SALARY:
            return salary()
        if self is PayrollBackupSection.PAYROLL:
            return payroll()
