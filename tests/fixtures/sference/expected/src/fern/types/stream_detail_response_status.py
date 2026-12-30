

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StreamDetailResponseStatus(enum.StrEnum):
    OPEN = "open"
    CANCELLED = "cancelled"
    ARCHIVED = "archived"

    def visit(
        self,
        open: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
        archived: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is StreamDetailResponseStatus.OPEN:
            return open()
        if self is StreamDetailResponseStatus.CANCELLED:
            return cancelled()
        if self is StreamDetailResponseStatus.ARCHIVED:
            return archived()
