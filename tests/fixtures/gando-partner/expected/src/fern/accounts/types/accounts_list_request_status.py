

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class AccountsListRequestStatus(enum.StrEnum):
    """
    Filter linked accounts: `active` (default, operable links), `revoked` (disconnected), or `all`.
    """

    ACTIVE = "active"
    REVOKED = "revoked"
    ALL = "all"

    def visit(
        self,
        active: typing.Callable[[], T_Result],
        revoked: typing.Callable[[], T_Result],
        all_: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AccountsListRequestStatus.ACTIVE:
            return active()
        if self is AccountsListRequestStatus.REVOKED:
            return revoked()
        if self is AccountsListRequestStatus.ALL:
            return all_()
