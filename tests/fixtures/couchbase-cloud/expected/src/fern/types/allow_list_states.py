

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AllowListStates(enum.StrEnum):
    ACTIVE = "active"
    PENDING = "pending"
    FAILED = "failed"
    EXPIRED = "expired"

    def visit(
        self,
        active: typing.Callable[[], T_Result],
        pending: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        expired: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AllowListStates.ACTIVE:
            return active()
        if self is AllowListStates.PENDING:
            return pending()
        if self is AllowListStates.FAILED:
            return failed()
        if self is AllowListStates.EXPIRED:
            return expired()
