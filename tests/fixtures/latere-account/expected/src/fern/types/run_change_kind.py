

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RunChangeKind(enum.StrEnum):
    CREATED = "created"
    CHANGED = "changed"
    REMOVED = "removed"

    def visit(
        self,
        created: typing.Callable[[], T_Result],
        changed: typing.Callable[[], T_Result],
        removed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RunChangeKind.CREATED:
            return created()
        if self is RunChangeKind.CHANGED:
            return changed()
        if self is RunChangeKind.REMOVED:
            return removed()
