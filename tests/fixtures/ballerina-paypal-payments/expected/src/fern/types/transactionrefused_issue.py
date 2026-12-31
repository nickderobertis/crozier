

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TransactionrefusedIssue(enum.StrEnum):
    TRANSACTION_REFUSED = "TRANSACTION_REFUSED"

    def visit(self, transaction_refused: typing.Callable[[], T_Result]) -> T_Result:
        if self is TransactionrefusedIssue.TRANSACTION_REFUSED:
            return transaction_refused()
