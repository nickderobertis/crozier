

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContextIndexKind(enum.StrEnum):
    NONE = "none"
    HNSW = "hnsw"

    def visit(self, none: typing.Callable[[], T_Result], hnsw: typing.Callable[[], T_Result]) -> T_Result:
        if self is ContextIndexKind.NONE:
            return none()
        if self is ContextIndexKind.HNSW:
            return hnsw()
