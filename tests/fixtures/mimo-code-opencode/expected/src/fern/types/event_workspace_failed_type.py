

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventWorkspaceFailedType(enum.StrEnum):
    WORKSPACE_FAILED = "workspace.failed"

    def visit(self, workspace_failed: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventWorkspaceFailedType.WORKSPACE_FAILED:
            return workspace_failed()
