

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ModifierRole(enum.StrEnum):
    WORKSPACE_ADMIN = "WORKSPACE_ADMIN"
    PROJECT_ADMIN = "PROJECT_ADMIN"

    def visit(
        self, workspace_admin: typing.Callable[[], T_Result], project_admin: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is ModifierRole.WORKSPACE_ADMIN:
            return workspace_admin()
        if self is ModifierRole.PROJECT_ADMIN:
            return project_admin()
