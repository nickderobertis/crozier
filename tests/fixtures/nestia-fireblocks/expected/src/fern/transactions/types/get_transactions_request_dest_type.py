

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetTransactionsRequestDestType(enum.StrEnum):
    VAULT_ACCOUNT = "VAULT_ACCOUNT"
    EXCHANGE_ACCOUNT = "EXCHANGE_ACCOUNT"
    INTERNAL_WALLET = "INTERNAL_WALLET"
    EXTERNAL_WALLET = "EXTERNAL_WALLET"
    FIAT_ACCOUNT = "FIAT_ACCOUNT"
    NETWORK_CONNECTION = "NETWORK_CONNECTION"
    COMPOUND = "COMPOUND"
    ONE_TIME_ADDRESS = "ONE_TIME_ADDRESS"
    END_USER_WALLET = "END_USER_WALLET"

    def visit(
        self,
        vault_account: typing.Callable[[], T_Result],
        exchange_account: typing.Callable[[], T_Result],
        internal_wallet: typing.Callable[[], T_Result],
        external_wallet: typing.Callable[[], T_Result],
        fiat_account: typing.Callable[[], T_Result],
        network_connection: typing.Callable[[], T_Result],
        compound: typing.Callable[[], T_Result],
        one_time_address: typing.Callable[[], T_Result],
        end_user_wallet: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetTransactionsRequestDestType.VAULT_ACCOUNT:
            return vault_account()
        if self is GetTransactionsRequestDestType.EXCHANGE_ACCOUNT:
            return exchange_account()
        if self is GetTransactionsRequestDestType.INTERNAL_WALLET:
            return internal_wallet()
        if self is GetTransactionsRequestDestType.EXTERNAL_WALLET:
            return external_wallet()
        if self is GetTransactionsRequestDestType.FIAT_ACCOUNT:
            return fiat_account()
        if self is GetTransactionsRequestDestType.NETWORK_CONNECTION:
            return network_connection()
        if self is GetTransactionsRequestDestType.COMPOUND:
            return compound()
        if self is GetTransactionsRequestDestType.ONE_TIME_ADDRESS:
            return one_time_address()
        if self is GetTransactionsRequestDestType.END_USER_WALLET:
            return end_user_wallet()
