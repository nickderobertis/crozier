

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PolicySrcOrDestType(enum.StrEnum):
    """
    * EXCHANGE - A third-party exchange account connected to your workspace
    * UNMANAGED - A unmanaged wallet outside of Fireblocks workspace
    * VAULT - An account in your Fireblocks Vault
    * NETWORK_CONNECTION - A connection in your Fireblocks network
    * COMPOUND - (deprecated) An asset retrieved by using the Compound DeFI protocol
    * FIAT_ACCOUNT - A third-party fiat account connected to your workspace
    * ONE_TIME_ADDRESS - A non-whitelisted asset from your Fireblocks Workspace
    * "*" - All types
    """

    EXCHANGE = "EXCHANGE"
    UNMANAGED = "UNMANAGED"
    VAULT = "VAULT"
    NETWORK_CONNECTION = "NETWORK_CONNECTION"
    COMPOUND = "COMPOUND"
    FIAT_ACCOUNT = "FIAT_ACCOUNT"
    ONE_TIME_ADDRESS = "ONE_TIME_ADDRESS"
    ALL = "*"

    def visit(
        self,
        exchange: typing.Callable[[], T_Result],
        unmanaged: typing.Callable[[], T_Result],
        vault: typing.Callable[[], T_Result],
        network_connection: typing.Callable[[], T_Result],
        compound: typing.Callable[[], T_Result],
        fiat_account: typing.Callable[[], T_Result],
        one_time_address: typing.Callable[[], T_Result],
        all_: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PolicySrcOrDestType.EXCHANGE:
            return exchange()
        if self is PolicySrcOrDestType.UNMANAGED:
            return unmanaged()
        if self is PolicySrcOrDestType.VAULT:
            return vault()
        if self is PolicySrcOrDestType.NETWORK_CONNECTION:
            return network_connection()
        if self is PolicySrcOrDestType.COMPOUND:
            return compound()
        if self is PolicySrcOrDestType.FIAT_ACCOUNT:
            return fiat_account()
        if self is PolicySrcOrDestType.ONE_TIME_ADDRESS:
            return one_time_address()
        if self is PolicySrcOrDestType.ALL:
            return all_()
