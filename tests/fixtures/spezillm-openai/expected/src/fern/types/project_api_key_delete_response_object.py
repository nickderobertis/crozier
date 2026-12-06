

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProjectApiKeyDeleteResponseObject(enum.StrEnum):
    ORGANIZATION_PROJECT_API_KEY_DELETED = "organization.project.api_key.deleted"

    def visit(self, organization_project_api_key_deleted: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProjectApiKeyDeleteResponseObject.ORGANIZATION_PROJECT_API_KEY_DELETED:
            return organization_project_api_key_deleted()
