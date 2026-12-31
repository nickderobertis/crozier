

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Payeeaccountlockedorclosed2Description(enum.StrEnum):
    TRANSACTION_COULD_NOT_COMPLETE_BECAUSE_PAYEE_ACCOUNT_IS_LOCKED_OR_CLOSED = (
        "Transaction could not complete because payee account is locked or closed."
    )

    def visit(
        self, transaction_could_not_complete_because_payee_account_is_locked_or_closed: typing.Callable[[], T_Result]
    ) -> T_Result:
        if (
            self
            is Payeeaccountlockedorclosed2Description.TRANSACTION_COULD_NOT_COMPLETE_BECAUSE_PAYEE_ACCOUNT_IS_LOCKED_OR_CLOSED
        ):
            return transaction_could_not_complete_because_payee_account_is_locked_or_closed()
