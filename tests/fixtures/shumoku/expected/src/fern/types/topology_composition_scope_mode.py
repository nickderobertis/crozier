

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TopologyCompositionScopeMode(enum.StrEnum):
    AUTO = "auto"
    OPEN = "open"
    CLOSED = "closed"

    def visit(
        self,
        auto: typing.Callable[[], T_Result],
        open: typing.Callable[[], T_Result],
        closed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TopologyCompositionScopeMode.AUTO:
            return auto()
        if self is TopologyCompositionScopeMode.OPEN:
            return open()
        if self is TopologyCompositionScopeMode.CLOSED:
            return closed()
