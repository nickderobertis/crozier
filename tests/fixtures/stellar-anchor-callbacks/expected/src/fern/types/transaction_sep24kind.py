

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TransactionSep24Kind(enum.StrEnum):
    DEPOSIT = "deposit"
    WITHDRAWAL = "withdrawal"

    def visit(self, deposit: typing.Callable[[], T_Result], withdrawal: typing.Callable[[], T_Result]) -> T_Result:
        if self is TransactionSep24Kind.DEPOSIT:
            return deposit()
        if self is TransactionSep24Kind.WITHDRAWAL:
            return withdrawal()
