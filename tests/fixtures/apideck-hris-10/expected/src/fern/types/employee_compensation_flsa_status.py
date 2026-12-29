

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EmployeeCompensationFlsaStatus(enum.StrEnum):
    """
    The FLSA status for this compensation.
    """

    EXEMPT = "exempt"
    SALARIED_NONEXEMPT = "salaried-nonexempt"
    NONEXEMPT = "nonexempt"
    OWNER = "owner"
    OTHER = "other"

    def visit(
        self,
        exempt: typing.Callable[[], T_Result],
        salaried_nonexempt: typing.Callable[[], T_Result],
        nonexempt: typing.Callable[[], T_Result],
        owner: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EmployeeCompensationFlsaStatus.EXEMPT:
            return exempt()
        if self is EmployeeCompensationFlsaStatus.SALARIED_NONEXEMPT:
            return salaried_nonexempt()
        if self is EmployeeCompensationFlsaStatus.NONEXEMPT:
            return nonexempt()
        if self is EmployeeCompensationFlsaStatus.OWNER:
            return owner()
        if self is EmployeeCompensationFlsaStatus.OTHER:
            return other()
