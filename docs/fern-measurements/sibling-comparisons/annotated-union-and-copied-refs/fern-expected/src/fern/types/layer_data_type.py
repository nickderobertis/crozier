

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LayerDataType(enum.StrEnum):
    MAP = "map"
    VECTOR = "vector"
    COVERAGE = "coverage"

    def visit(
        self,
        map_: typing.Callable[[], T_Result],
        vector: typing.Callable[[], T_Result],
        coverage: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LayerDataType.MAP:
            return map_()
        if self is LayerDataType.VECTOR:
            return vector()
        if self is LayerDataType.COVERAGE:
            return coverage()
