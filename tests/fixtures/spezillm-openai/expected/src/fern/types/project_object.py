

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProjectObject(enum.StrEnum):
    """
    The object type, which is always `organization.project`
    """

    ORGANIZATION_PROJECT = "organization.project"

    def visit(self, organization_project: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProjectObject.ORGANIZATION_PROJECT:
            return organization_project()
