

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventWorktreeReadyType(enum.StrEnum):
    WORKTREE_READY = "worktree.ready"

    def visit(self, worktree_ready: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventWorktreeReadyType.WORKTREE_READY:
            return worktree_ready()
