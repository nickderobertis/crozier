

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PairStatus(enum.StrEnum):
    PENDING = "pending"
    APPROVED = "approved"
    EXPIRED = "expired"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        approved: typing.Callable[[], T_Result],
        expired: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PairStatus.PENDING:
            return pending()
        if self is PairStatus.APPROVED:
            return approved()
        if self is PairStatus.EXPIRED:
            return expired()
