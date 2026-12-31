

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Payeraccountlockedorclosed1Description(enum.StrEnum):
    THE_PAYER_ACCOUNT_CANNOT_BE_USED_FOR_THIS_TRANSACTION = "The payer account cannot be used for this transaction."

    def visit(self, the_payer_account_cannot_be_used_for_this_transaction: typing.Callable[[], T_Result]) -> T_Result:
        if self is Payeraccountlockedorclosed1Description.THE_PAYER_ACCOUNT_CANNOT_BE_USED_FOR_THIS_TRANSACTION:
            return the_payer_account_cannot_be_used_for_this_transaction()
