

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetTransactionsRequestSourceType(enum.StrEnum):
    VAULT_ACCOUNT = "VAULT_ACCOUNT"
    EXCHANGE_ACCOUNT = "EXCHANGE_ACCOUNT"
    INTERNAL_WALLET = "INTERNAL_WALLET"
    EXTERNAL_WALLET = "EXTERNAL_WALLET"
    FIAT_ACCOUNT = "FIAT_ACCOUNT"
    NETWORK_CONNECTION = "NETWORK_CONNECTION"
    COMPOUND = "COMPOUND"
    UNKNOWN = "UNKNOWN"
    GAS_STATION = "GAS_STATION"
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
        unknown: typing.Callable[[], T_Result],
        gas_station: typing.Callable[[], T_Result],
        end_user_wallet: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetTransactionsRequestSourceType.VAULT_ACCOUNT:
            return vault_account()
        if self is GetTransactionsRequestSourceType.EXCHANGE_ACCOUNT:
            return exchange_account()
        if self is GetTransactionsRequestSourceType.INTERNAL_WALLET:
            return internal_wallet()
        if self is GetTransactionsRequestSourceType.EXTERNAL_WALLET:
            return external_wallet()
        if self is GetTransactionsRequestSourceType.FIAT_ACCOUNT:
            return fiat_account()
        if self is GetTransactionsRequestSourceType.NETWORK_CONNECTION:
            return network_connection()
        if self is GetTransactionsRequestSourceType.COMPOUND:
            return compound()
        if self is GetTransactionsRequestSourceType.UNKNOWN:
            return unknown()
        if self is GetTransactionsRequestSourceType.GAS_STATION:
            return gas_station()
        if self is GetTransactionsRequestSourceType.END_USER_WALLET:
            return end_user_wallet()
