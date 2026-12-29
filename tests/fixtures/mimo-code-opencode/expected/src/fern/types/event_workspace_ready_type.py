

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventWorkspaceReadyType(enum.StrEnum):
    WORKSPACE_READY = "workspace.ready"

    def visit(self, workspace_ready: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventWorkspaceReadyType.WORKSPACE_READY:
            return workspace_ready()
