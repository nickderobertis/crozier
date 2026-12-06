

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeResponseCreateParamsMaxResponseOutputTokensOne(enum.StrEnum):
    INF = "inf"

    def visit(self, inf: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeResponseCreateParamsMaxResponseOutputTokensOne.INF:
            return inf()
