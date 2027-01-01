

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ListingState(enum.StrEnum):
    NONE = "none"
    PENDING = "pending"
    LISTED = "listed"
    DECLINED = "declined"
    REMOVED = "removed"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        pending: typing.Callable[[], T_Result],
        listed: typing.Callable[[], T_Result],
        declined: typing.Callable[[], T_Result],
        removed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ListingState.NONE:
            return none()
        if self is ListingState.PENDING:
            return pending()
        if self is ListingState.LISTED:
            return listed()
        if self is ListingState.DECLINED:
            return declined()
        if self is ListingState.REMOVED:
            return removed()
