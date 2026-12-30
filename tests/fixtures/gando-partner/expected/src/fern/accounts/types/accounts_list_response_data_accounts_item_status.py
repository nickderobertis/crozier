

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class AccountsListResponseDataAccountsItemStatus(enum.StrEnum):
    """
    Partner link status: `active` (operations allowed) or `revoked` (403 on deposits)
    """

    ACTIVE = "active"
    REVOKED = "revoked"

    def visit(self, active: typing.Callable[[], T_Result], revoked: typing.Callable[[], T_Result]) -> T_Result:
        if self is AccountsListResponseDataAccountsItemStatus.ACTIVE:
            return active()
        if self is AccountsListResponseDataAccountsItemStatus.REVOKED:
            return revoked()
