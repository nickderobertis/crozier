

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StreamListItemResponseStatus(enum.StrEnum):
    OPEN = "open"
    CANCELLED = "cancelled"
    ARCHIVED = "archived"

    def visit(
        self,
        open: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
        archived: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is StreamListItemResponseStatus.OPEN:
            return open()
        if self is StreamListItemResponseStatus.CANCELLED:
            return cancelled()
        if self is StreamListItemResponseStatus.ARCHIVED:
            return archived()
