

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProjectApiKeyObject(enum.StrEnum):
    """
    The object type, which is always `organization.project.api_key`
    """

    ORGANIZATION_PROJECT_API_KEY = "organization.project.api_key"

    def visit(self, organization_project_api_key: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProjectApiKeyObject.ORGANIZATION_PROJECT_API_KEY:
            return organization_project_api_key()
