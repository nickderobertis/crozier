

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FieldChangeOp(enum.StrEnum):
    """
    Kind of change. Renames are NOT a first-class op — represent them
    as a `removed` + `added` pair (semantic intent goes into
    `change_summary` / `change_notes`).
    """

    ADDED = "added"
    REMOVED = "removed"
    TYPE_CHANGED = "type-changed"

    def visit(
        self,
        added: typing.Callable[[], T_Result],
        removed: typing.Callable[[], T_Result],
        type_changed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FieldChangeOp.ADDED:
            return added()
        if self is FieldChangeOp.REMOVED:
            return removed()
        if self is FieldChangeOp.TYPE_CHANGED:
            return type_changed()
