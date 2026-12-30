

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LegStreamViewState(enum.StrEnum):
    """
    Negotiation state.
    """

    PENDING = "pending"
    ACTIVE = "active"
    REMOVED = "removed"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        active: typing.Callable[[], T_Result],
        removed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LegStreamViewState.PENDING:
            return pending()
        if self is LegStreamViewState.ACTIVE:
            return active()
        if self is LegStreamViewState.REMOVED:
            return removed()
