

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PayeeAccountType(enum.StrEnum):
    """
    - VAULT_ACCOUNT      a native Fireblocks vault account
    - EXCHANGE_ACCOUNT     a third-party exchange account
    - INTERNAL_WALLET     a whitelisted address marked as internal to the workspace/organization
    - EXTERNAL_WALLET    a whitelisted address marked as external
    - NETWORK_CONNECTION    a member of the Fireblocks network
    - FIAT_ACCOUNT    a third-party account of a fiat bank (Signature, BCB, etc)
    """

    VAULT_ACCOUNT = "VAULT_ACCOUNT"
    EXCHANGE_ACCOUNT = "EXCHANGE_ACCOUNT"
    INTERNAL_WALLET = "INTERNAL_WALLET"
    EXTERNAL_WALLET = "EXTERNAL_WALLET"
    NETWORK_CONNECTION = "NETWORK_CONNECTION"
    FIAT_ACCOUNT = "FIAT_ACCOUNT"

    def visit(
        self,
        vault_account: typing.Callable[[], T_Result],
        exchange_account: typing.Callable[[], T_Result],
        internal_wallet: typing.Callable[[], T_Result],
        external_wallet: typing.Callable[[], T_Result],
        network_connection: typing.Callable[[], T_Result],
        fiat_account: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PayeeAccountType.VAULT_ACCOUNT:
            return vault_account()
        if self is PayeeAccountType.EXCHANGE_ACCOUNT:
            return exchange_account()
        if self is PayeeAccountType.INTERNAL_WALLET:
            return internal_wallet()
        if self is PayeeAccountType.EXTERNAL_WALLET:
            return external_wallet()
        if self is PayeeAccountType.NETWORK_CONNECTION:
            return network_connection()
        if self is PayeeAccountType.FIAT_ACCOUNT:
            return fiat_account()
