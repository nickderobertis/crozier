

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeSessionMaxResponseOutputTokensOne(enum.StrEnum):
    INF = "inf"

    def visit(self, inf: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeSessionMaxResponseOutputTokensOne.INF:
            return inf()
