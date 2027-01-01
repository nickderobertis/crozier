

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ListListingsRequestState(enum.StrEnum):
    PENDING = "pending"
    LISTED = "listed"
    DECLINED = "declined"
    REMOVED = "removed"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        listed: typing.Callable[[], T_Result],
        declined: typing.Callable[[], T_Result],
        removed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ListListingsRequestState.PENDING:
            return pending()
        if self is ListListingsRequestState.LISTED:
            return listed()
        if self is ListListingsRequestState.DECLINED:
            return declined()
        if self is ListListingsRequestState.REMOVED:
            return removed()
