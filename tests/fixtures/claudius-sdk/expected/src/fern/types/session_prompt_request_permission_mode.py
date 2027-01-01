

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SessionPromptRequestPermissionMode(enum.StrEnum):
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
        if self is SessionPromptRequestPermissionMode.DEFAULT:
            return default()
        if self is SessionPromptRequestPermissionMode.PLAN:
            return plan()
        if self is SessionPromptRequestPermissionMode.ACCEPT_EDITS:
            return accept_edits()
        if self is SessionPromptRequestPermissionMode.BYPASS_PERMISSIONS:
            return bypass_permissions()
