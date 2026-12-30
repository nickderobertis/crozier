

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ListEventsRequestSortBy(enum.StrEnum):
    TIMESTAMP = "timestamp"

    def visit(self, timestamp: typing.Callable[[], T_Result]) -> T_Result:
        if self is ListEventsRequestSortBy.TIMESTAMP:
            return timestamp()
