

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Transactionrefused1Issue(enum.StrEnum):
    TRANSACTION_REFUSED = "TRANSACTION_REFUSED"

    def visit(self, transaction_refused: typing.Callable[[], T_Result]) -> T_Result:
        if self is Transactionrefused1Issue.TRANSACTION_REFUSED:
            return transaction_refused()
