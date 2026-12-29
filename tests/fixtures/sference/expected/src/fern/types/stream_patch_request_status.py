

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StreamPatchRequestStatus(enum.StrEnum):
    ARCHIVED = "archived"
    CANCELLED = "cancelled"

    def visit(self, archived: typing.Callable[[], T_Result], cancelled: typing.Callable[[], T_Result]) -> T_Result:
        if self is StreamPatchRequestStatus.ARCHIVED:
            return archived()
        if self is StreamPatchRequestStatus.CANCELLED:
            return cancelled()
