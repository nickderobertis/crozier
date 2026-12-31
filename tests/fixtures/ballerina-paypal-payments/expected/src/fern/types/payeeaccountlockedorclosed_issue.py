

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PayeeaccountlockedorclosedIssue(enum.StrEnum):
    PAYEE_ACCOUNT_LOCKED_OR_CLOSED = "PAYEE_ACCOUNT_LOCKED_OR_CLOSED"

    def visit(self, payee_account_locked_or_closed: typing.Callable[[], T_Result]) -> T_Result:
        if self is PayeeaccountlockedorclosedIssue.PAYEE_ACCOUNT_LOCKED_OR_CLOSED:
            return payee_account_locked_or_closed()
