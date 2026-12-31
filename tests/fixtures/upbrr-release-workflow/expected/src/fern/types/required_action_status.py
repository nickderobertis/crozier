

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RequiredActionStatus(enum.StrEnum):
    PENDING = "pending"
    RESOLVED = "resolved"
    EXPIRED = "expired"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        resolved: typing.Callable[[], T_Result],
        expired: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RequiredActionStatus.PENDING:
            return pending()
        if self is RequiredActionStatus.RESOLVED:
            return resolved()
        if self is RequiredActionStatus.EXPIRED:
            return expired()
