

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ReleaseStatus(enum.StrEnum):
    PENDING = "pending"
    RELEASED = "released"
    SUPERSEDED = "superseded"
    REFUSED = "refused"
    FAILED = "failed"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        released: typing.Callable[[], T_Result],
        superseded: typing.Callable[[], T_Result],
        refused: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ReleaseStatus.PENDING:
            return pending()
        if self is ReleaseStatus.RELEASED:
            return released()
        if self is ReleaseStatus.SUPERSEDED:
            return superseded()
        if self is ReleaseStatus.REFUSED:
            return refused()
        if self is ReleaseStatus.FAILED:
            return failed()
