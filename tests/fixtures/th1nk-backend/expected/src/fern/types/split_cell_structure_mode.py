

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SplitCellStructureMode(enum.StrEnum):
    """
    The mode to split the entries.
    Can be either 'row' or 'column'.
    'row' will split the entries into multiple rows.
    'column' will split the entries into multiple columns.
    """

    ROW = "row"
    COLUMN = "column"

    def visit(self, row: typing.Callable[[], T_Result], column: typing.Callable[[], T_Result]) -> T_Result:
        if self is SplitCellStructureMode.ROW:
            return row()
        if self is SplitCellStructureMode.COLUMN:
            return column()
