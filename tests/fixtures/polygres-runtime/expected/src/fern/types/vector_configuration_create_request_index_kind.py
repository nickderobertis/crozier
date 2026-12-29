

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VectorConfigurationCreateRequestIndexKind(enum.StrEnum):
    NONE = "none"
    HNSW = "hnsw"

    def visit(self, none: typing.Callable[[], T_Result], hnsw: typing.Callable[[], T_Result]) -> T_Result:
        if self is VectorConfigurationCreateRequestIndexKind.NONE:
            return none()
        if self is VectorConfigurationCreateRequestIndexKind.HNSW:
            return hnsw()
