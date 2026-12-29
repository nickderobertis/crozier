

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SnapshotFileDiffStatus(enum.StrEnum):
    ADDED = "added"
    DELETED = "deleted"
    MODIFIED = "modified"

    def visit(
        self,
        added: typing.Callable[[], T_Result],
        deleted: typing.Callable[[], T_Result],
        modified: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SnapshotFileDiffStatus.ADDED:
            return added()
        if self is SnapshotFileDiffStatus.DELETED:
            return deleted()
        if self is SnapshotFileDiffStatus.MODIFIED:
            return modified()
