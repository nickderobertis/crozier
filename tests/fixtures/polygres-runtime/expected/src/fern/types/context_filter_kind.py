

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContextFilterKind(enum.StrEnum):
    COLUMN = "column"
    JSONB_PATH = "jsonb_path"

    def visit(self, column: typing.Callable[[], T_Result], jsonb_path: typing.Callable[[], T_Result]) -> T_Result:
        if self is ContextFilterKind.COLUMN:
            return column()
        if self is ContextFilterKind.JSONB_PATH:
            return jsonb_path()
