

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ExpenseCategoryPreApprove(enum.StrEnum):
    """
    Whether expenses in this category are pre-approved
    """

    YES = "Yes"
    NO = "No"

    def visit(self, yes: typing.Callable[[], T_Result], no: typing.Callable[[], T_Result]) -> T_Result:
        if self is ExpenseCategoryPreApprove.YES:
            return yes()
        if self is ExpenseCategoryPreApprove.NO:
            return no()
