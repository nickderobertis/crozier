

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NormExpenseInputBucket(enum.StrEnum):
    """
    Which Lifecare bucket the expense posts to
    """

    EXPENSE = "EXPENSE"
    SPECIAL_EXPENSE = "SPECIAL_EXPENSE"

    def visit(self, expense: typing.Callable[[], T_Result], special_expense: typing.Callable[[], T_Result]) -> T_Result:
        if self is NormExpenseInputBucket.EXPENSE:
            return expense()
        if self is NormExpenseInputBucket.SPECIAL_EXPENSE:
            return special_expense()
