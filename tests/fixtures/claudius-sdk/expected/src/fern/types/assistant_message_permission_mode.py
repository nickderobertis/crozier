

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantMessagePermissionMode(enum.StrEnum):
    DEFAULT = "default"
    PLAN = "plan"
    ACCEPT_EDITS = "acceptEdits"
    BYPASS_PERMISSIONS = "bypassPermissions"

    def visit(
        self,
        default: typing.Callable[[], T_Result],
        plan: typing.Callable[[], T_Result],
        accept_edits: typing.Callable[[], T_Result],
        bypass_permissions: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantMessagePermissionMode.DEFAULT:
            return default()
        if self is AssistantMessagePermissionMode.PLAN:
            return plan()
        if self is AssistantMessagePermissionMode.ACCEPT_EDITS:
            return accept_edits()
        if self is AssistantMessagePermissionMode.BYPASS_PERMISSIONS:
            return bypass_permissions()
