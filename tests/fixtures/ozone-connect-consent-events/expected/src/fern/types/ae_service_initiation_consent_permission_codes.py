

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeServiceInitiationConsentPermissionCodes(enum.StrEnum):
    READ_ACCOUNTS_BASIC = "ReadAccountsBasic"
    READ_ACCOUNTS_DETAIL = "ReadAccountsDetail"
    READ_BALANCES = "ReadBalances"
    READ_REFUND_ACCOUNT = "ReadRefundAccount"

    def visit(
        self,
        read_accounts_basic: typing.Callable[[], T_Result],
        read_accounts_detail: typing.Callable[[], T_Result],
        read_balances: typing.Callable[[], T_Result],
        read_refund_account: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeServiceInitiationConsentPermissionCodes.READ_ACCOUNTS_BASIC:
            return read_accounts_basic()
        if self is AeServiceInitiationConsentPermissionCodes.READ_ACCOUNTS_DETAIL:
            return read_accounts_detail()
        if self is AeServiceInitiationConsentPermissionCodes.READ_BALANCES:
            return read_balances()
        if self is AeServiceInitiationConsentPermissionCodes.READ_REFUND_ACCOUNT:
            return read_refund_account()
