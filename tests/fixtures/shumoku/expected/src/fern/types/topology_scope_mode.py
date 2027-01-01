

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TopologyScopeMode(enum.StrEnum):
    AUTO = "auto"
    OPEN = "open"
    CLOSED = "closed"

    def visit(
        self,
        auto: typing.Callable[[], T_Result],
        open: typing.Callable[[], T_Result],
        closed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TopologyScopeMode.AUTO:
            return auto()
        if self is TopologyScopeMode.OPEN:
            return open()
        if self is TopologyScopeMode.CLOSED:
            return closed()
