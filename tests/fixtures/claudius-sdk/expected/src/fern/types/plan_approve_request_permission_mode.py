

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PlanApproveRequestPermissionMode(enum.StrEnum):
    DEFAULT = "default"
    ACCEPT_EDITS = "acceptEdits"
    BYPASS_PERMISSIONS = "bypassPermissions"

    def visit(
        self,
        default: typing.Callable[[], T_Result],
        accept_edits: typing.Callable[[], T_Result],
        bypass_permissions: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PlanApproveRequestPermissionMode.DEFAULT:
            return default()
        if self is PlanApproveRequestPermissionMode.ACCEPT_EDITS:
            return accept_edits()
        if self is PlanApproveRequestPermissionMode.BYPASS_PERMISSIONS:
            return bypass_permissions()
