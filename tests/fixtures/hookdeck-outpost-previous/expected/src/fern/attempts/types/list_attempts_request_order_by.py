

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ListAttemptsRequestOrderBy(enum.StrEnum):
    TIME = "time"

    def visit(self, time: typing.Callable[[], T_Result]) -> T_Result:
        if self is ListAttemptsRequestOrderBy.TIME:
            return time()
