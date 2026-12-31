

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PayeraccountlockedorclosedIssue(enum.StrEnum):
    PAYER_ACCOUNT_LOCKED_OR_CLOSED = "PAYER_ACCOUNT_LOCKED_OR_CLOSED"

    def visit(self, payer_account_locked_or_closed: typing.Callable[[], T_Result]) -> T_Result:
        if self is PayeraccountlockedorclosedIssue.PAYER_ACCOUNT_LOCKED_OR_CLOSED:
            return payer_account_locked_or_closed()
