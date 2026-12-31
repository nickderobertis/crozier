

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HeaderPlacementType(enum.StrEnum):
    """
    Defines how headers are inserted in the table.
    """

    INSERT_AT_TOP = "INSERT_AT_TOP"
    REPLACE_FIRST_ROW = "REPLACE_FIRST_ROW"

    def visit(
        self, insert_at_top: typing.Callable[[], T_Result], replace_first_row: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is HeaderPlacementType.INSERT_AT_TOP:
            return insert_at_top()
        if self is HeaderPlacementType.REPLACE_FIRST_ROW:
            return replace_first_row()
