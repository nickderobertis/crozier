

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DiffEntryStatus(enum.StrEnum):
    ADDED = "added"
    REMOVED = "removed"
    MODIFIED = "modified"
    RENAMED = "renamed"
    COPIED = "copied"
    CHANGED = "changed"
    UNCHANGED = "unchanged"

    def visit(
        self,
        added: typing.Callable[[], T_Result],
        removed: typing.Callable[[], T_Result],
        modified: typing.Callable[[], T_Result],
        renamed: typing.Callable[[], T_Result],
        copied: typing.Callable[[], T_Result],
        changed: typing.Callable[[], T_Result],
        unchanged: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DiffEntryStatus.ADDED:
            return added()
        if self is DiffEntryStatus.REMOVED:
            return removed()
        if self is DiffEntryStatus.MODIFIED:
            return modified()
        if self is DiffEntryStatus.RENAMED:
            return renamed()
        if self is DiffEntryStatus.COPIED:
            return copied()
        if self is DiffEntryStatus.CHANGED:
            return changed()
        if self is DiffEntryStatus.UNCHANGED:
            return unchanged()
