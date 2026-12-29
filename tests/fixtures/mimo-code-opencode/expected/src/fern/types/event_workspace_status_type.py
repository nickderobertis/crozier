

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventWorkspaceStatusType(enum.StrEnum):
    WORKSPACE_STATUS = "workspace.status"

    def visit(self, workspace_status: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventWorkspaceStatusType.WORKSPACE_STATUS:
            return workspace_status()
