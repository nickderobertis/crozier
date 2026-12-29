

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventWorktreeFailedType(enum.StrEnum):
    WORKTREE_FAILED = "worktree.failed"

    def visit(self, worktree_failed: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventWorktreeFailedType.WORKTREE_FAILED:
            return worktree_failed()
