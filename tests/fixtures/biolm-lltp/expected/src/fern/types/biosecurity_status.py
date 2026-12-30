

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BiosecurityStatus(enum.StrEnum):
    """
    Biosecurity screening outcome
    """

    CLEARED = "CLEARED"
    FLAGGED = "FLAGGED"
    PENDING = "PENDING"

    def visit(
        self,
        cleared: typing.Callable[[], T_Result],
        flagged: typing.Callable[[], T_Result],
        pending: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BiosecurityStatus.CLEARED:
            return cleared()
        if self is BiosecurityStatus.FLAGGED:
            return flagged()
        if self is BiosecurityStatus.PENDING:
            return pending()
