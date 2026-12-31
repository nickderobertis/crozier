

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GitFileStatusStatus(enum.StrEnum):
    MODIFIED = "modified"
    ADDED = "added"
    DELETED = "deleted"
    UNTRACKED = "untracked"
    RENAMED = "renamed"
    COPIED = "copied"

    def visit(
        self,
        modified: typing.Callable[[], T_Result],
        added: typing.Callable[[], T_Result],
        deleted: typing.Callable[[], T_Result],
        untracked: typing.Callable[[], T_Result],
        renamed: typing.Callable[[], T_Result],
        copied: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GitFileStatusStatus.MODIFIED:
            return modified()
        if self is GitFileStatusStatus.ADDED:
            return added()
        if self is GitFileStatusStatus.DELETED:
            return deleted()
        if self is GitFileStatusStatus.UNTRACKED:
            return untracked()
        if self is GitFileStatusStatus.RENAMED:
            return renamed()
        if self is GitFileStatusStatus.COPIED:
            return copied()
