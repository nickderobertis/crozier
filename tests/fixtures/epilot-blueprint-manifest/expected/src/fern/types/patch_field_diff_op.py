

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PatchFieldDiffOp(enum.StrEnum):
    CHANGED = "changed"
    ADDED = "added"
    REMOVED = "removed"

    def visit(
        self,
        changed: typing.Callable[[], T_Result],
        added: typing.Callable[[], T_Result],
        removed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PatchFieldDiffOp.CHANGED:
            return changed()
        if self is PatchFieldDiffOp.ADDED:
            return added()
        if self is PatchFieldDiffOp.REMOVED:
            return removed()
