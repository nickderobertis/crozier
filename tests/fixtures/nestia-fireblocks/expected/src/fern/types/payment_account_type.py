

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PaymentAccountType(enum.StrEnum):
    VAULT_ACCOUNT = "VAULT_ACCOUNT"
    EXCHANGE_ACCOUNT = "EXCHANGE_ACCOUNT"
    FIAT_ACCOUNT = "FIAT_ACCOUNT"

    def visit(
        self,
        vault_account: typing.Callable[[], T_Result],
        exchange_account: typing.Callable[[], T_Result],
        fiat_account: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PaymentAccountType.VAULT_ACCOUNT:
            return vault_account()
        if self is PaymentAccountType.EXCHANGE_ACCOUNT:
            return exchange_account()
        if self is PaymentAccountType.FIAT_ACCOUNT:
            return fiat_account()
