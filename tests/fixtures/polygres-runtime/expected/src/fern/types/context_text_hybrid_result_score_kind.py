

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContextTextHybridResultScoreKind(enum.StrEnum):
    RRF = "rrf"

    def visit(self, rrf: typing.Callable[[], T_Result]) -> T_Result:
        if self is ContextTextHybridResultScoreKind.RRF:
            return rrf()
