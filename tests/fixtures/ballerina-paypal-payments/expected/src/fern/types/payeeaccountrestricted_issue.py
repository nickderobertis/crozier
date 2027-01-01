

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PayeeaccountrestrictedIssue(enum.StrEnum):
    PAYEE_ACCOUNT_RESTRICTED = "PAYEE_ACCOUNT_RESTRICTED"

    def visit(self, payee_account_restricted: typing.Callable[[], T_Result]) -> T_Result:
        if self is PayeeaccountrestrictedIssue.PAYEE_ACCOUNT_RESTRICTED:
            return payee_account_restricted()
