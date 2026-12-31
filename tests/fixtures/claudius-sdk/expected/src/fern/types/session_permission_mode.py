

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SessionPermissionMode(enum.StrEnum):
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
        if self is SessionPermissionMode.DEFAULT:
            return default()
        if self is SessionPermissionMode.PLAN:
            return plan()
        if self is SessionPermissionMode.ACCEPT_EDITS:
            return accept_edits()
        if self is SessionPermissionMode.BYPASS_PERMISSIONS:
            return bypass_permissions()
