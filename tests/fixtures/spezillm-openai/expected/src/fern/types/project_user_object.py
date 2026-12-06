

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProjectUserObject(enum.StrEnum):
    """
    The object type, which is always `organization.project.user`
    """

    ORGANIZATION_PROJECT_USER = "organization.project.user"

    def visit(self, organization_project_user: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProjectUserObject.ORGANIZATION_PROJECT_USER:
            return organization_project_user()
