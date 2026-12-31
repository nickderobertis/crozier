

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NormExpenseRowBucket(enum.StrEnum):
    """
    Which Lifecare bucket the expense posts to
    """

    EXPENSE = "EXPENSE"
    SPECIAL_EXPENSE = "SPECIAL_EXPENSE"

    def visit(self, expense: typing.Callable[[], T_Result], special_expense: typing.Callable[[], T_Result]) -> T_Result:
        if self is NormExpenseRowBucket.EXPENSE:
            return expense()
        if self is NormExpenseRowBucket.SPECIAL_EXPENSE:
            return special_expense()
