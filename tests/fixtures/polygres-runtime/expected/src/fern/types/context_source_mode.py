

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContextSourceMode(enum.StrEnum):
    EXISTING = "existing"
    ADD_COLUMN = "add_column"
    NEW_TABLE = "new_table"

    def visit(
        self,
        existing: typing.Callable[[], T_Result],
        add_column: typing.Callable[[], T_Result],
        new_table: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ContextSourceMode.EXISTING:
            return existing()
        if self is ContextSourceMode.ADD_COLUMN:
            return add_column()
        if self is ContextSourceMode.NEW_TABLE:
            return new_table()
