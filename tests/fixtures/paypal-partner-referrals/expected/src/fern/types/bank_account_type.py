

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BankAccountType(enum.StrEnum):
    """
    The type of bank account.
    """

    CHECKING = "CHECKING"
    SAVINGS = "SAVINGS"

    def visit(self, checking: typing.Callable[[], T_Result], savings: typing.Callable[[], T_Result]) -> T_Result:
        if self is BankAccountType.CHECKING:
            return checking()
        if self is BankAccountType.SAVINGS:
            return savings()
