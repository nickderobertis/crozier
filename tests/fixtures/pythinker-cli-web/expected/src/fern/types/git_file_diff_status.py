

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GitFileDiffStatus(enum.StrEnum):
    """
    File change status
    """

    ADDED = "added"
    MODIFIED = "modified"
    DELETED = "deleted"
    RENAMED = "renamed"

    def visit(
        self,
        added: typing.Callable[[], T_Result],
        modified: typing.Callable[[], T_Result],
        deleted: typing.Callable[[], T_Result],
        renamed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GitFileDiffStatus.ADDED:
            return added()
        if self is GitFileDiffStatus.MODIFIED:
            return modified()
        if self is GitFileDiffStatus.DELETED:
            return deleted()
        if self is GitFileDiffStatus.RENAMED:
            return renamed()
