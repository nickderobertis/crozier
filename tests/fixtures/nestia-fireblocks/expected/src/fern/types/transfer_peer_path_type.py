

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TransferPeerPathType(enum.StrEnum):
    VAULT_ACCOUNT = "VAULT_ACCOUNT"
    EXCHANGE_ACCOUNT = "EXCHANGE_ACCOUNT"
    INTERNAL_WALLET = "INTERNAL_WALLET"
    EXTERNAL_WALLET = "EXTERNAL_WALLET"
    NETWORK_CONNECTION = "NETWORK_CONNECTION"
    FIAT_ACCOUNT = "FIAT_ACCOUNT"
    COMPOUND = "COMPOUND"
    GAS_STATION = "GAS_STATION"
    ONE_TIME_ADDRESS = "ONE_TIME_ADDRESS"
    UNKNOWN = "UNKNOWN"
    END_USER_WALLET = "END_USER_WALLET"

    def visit(
        self,
        vault_account: typing.Callable[[], T_Result],
        exchange_account: typing.Callable[[], T_Result],
        internal_wallet: typing.Callable[[], T_Result],
        external_wallet: typing.Callable[[], T_Result],
        network_connection: typing.Callable[[], T_Result],
        fiat_account: typing.Callable[[], T_Result],
        compound: typing.Callable[[], T_Result],
        gas_station: typing.Callable[[], T_Result],
        one_time_address: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
        end_user_wallet: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TransferPeerPathType.VAULT_ACCOUNT:
            return vault_account()
        if self is TransferPeerPathType.EXCHANGE_ACCOUNT:
            return exchange_account()
        if self is TransferPeerPathType.INTERNAL_WALLET:
            return internal_wallet()
        if self is TransferPeerPathType.EXTERNAL_WALLET:
            return external_wallet()
        if self is TransferPeerPathType.NETWORK_CONNECTION:
            return network_connection()
        if self is TransferPeerPathType.FIAT_ACCOUNT:
            return fiat_account()
        if self is TransferPeerPathType.COMPOUND:
            return compound()
        if self is TransferPeerPathType.GAS_STATION:
            return gas_station()
        if self is TransferPeerPathType.ONE_TIME_ADDRESS:
            return one_time_address()
        if self is TransferPeerPathType.UNKNOWN:
            return unknown()
        if self is TransferPeerPathType.END_USER_WALLET:
            return end_user_wallet()
