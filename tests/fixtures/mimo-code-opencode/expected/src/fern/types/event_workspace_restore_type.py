

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventWorkspaceRestoreType(enum.StrEnum):
    WORKSPACE_RESTORE = "workspace.restore"

    def visit(self, workspace_restore: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventWorkspaceRestoreType.WORKSPACE_RESTORE:
            return workspace_restore()
