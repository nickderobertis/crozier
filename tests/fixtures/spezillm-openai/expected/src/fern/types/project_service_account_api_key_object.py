

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProjectServiceAccountApiKeyObject(enum.StrEnum):
    """
    The object type, which is always `organization.project.service_account.api_key`
    """

    ORGANIZATION_PROJECT_SERVICE_ACCOUNT_API_KEY = "organization.project.service_account.api_key"

    def visit(self, organization_project_service_account_api_key: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProjectServiceAccountApiKeyObject.ORGANIZATION_PROJECT_SERVICE_ACCOUNT_API_KEY:
            return organization_project_service_account_api_key()
