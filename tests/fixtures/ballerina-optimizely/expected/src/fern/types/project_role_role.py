

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProjectRoleRole(enum.StrEnum):
    ADMINISTRATOR = "administrator"
    VIEWER = "viewer"
    RESTRICTED_EDITOR = "restricted_editor"
    EDITOR = "editor"
    RESTRICTED_PUBLISHER = "restricted_publisher"
    PUBLISHER = "publisher"
    PROJECT_OWNER = "project_owner"

    def visit(
        self,
        administrator: typing.Callable[[], T_Result],
        viewer: typing.Callable[[], T_Result],
        restricted_editor: typing.Callable[[], T_Result],
        editor: typing.Callable[[], T_Result],
        restricted_publisher: typing.Callable[[], T_Result],
        publisher: typing.Callable[[], T_Result],
        project_owner: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ProjectRoleRole.ADMINISTRATOR:
            return administrator()
        if self is ProjectRoleRole.VIEWER:
            return viewer()
        if self is ProjectRoleRole.RESTRICTED_EDITOR:
            return restricted_editor()
        if self is ProjectRoleRole.EDITOR:
            return editor()
        if self is ProjectRoleRole.RESTRICTED_PUBLISHER:
            return restricted_publisher()
        if self is ProjectRoleRole.PUBLISHER:
            return publisher()
        if self is ProjectRoleRole.PROJECT_OWNER:
            return project_owner()
