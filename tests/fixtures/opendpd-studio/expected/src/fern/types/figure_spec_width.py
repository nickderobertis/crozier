

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FigureSpecWidth(enum.StrEnum):
    SINGLE_COLUMN = "single_column"
    DOUBLE_COLUMN = "double_column"

    def visit(
        self, single_column: typing.Callable[[], T_Result], double_column: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is FigureSpecWidth.SINGLE_COLUMN:
            return single_column()
        if self is FigureSpecWidth.DOUBLE_COLUMN:
            return double_column()
