

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProjectUserDeleteResponseObject(enum.StrEnum):
    ORGANIZATION_PROJECT_USER_DELETED = "organization.project.user.deleted"

    def visit(self, organization_project_user_deleted: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProjectUserDeleteResponseObject.ORGANIZATION_PROJECT_USER_DELETED:
            return organization_project_user_deleted()
