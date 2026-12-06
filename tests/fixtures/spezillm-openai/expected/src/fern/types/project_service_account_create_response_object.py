

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProjectServiceAccountCreateResponseObject(enum.StrEnum):
    ORGANIZATION_PROJECT_SERVICE_ACCOUNT = "organization.project.service_account"

    def visit(self, organization_project_service_account: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProjectServiceAccountCreateResponseObject.ORGANIZATION_PROJECT_SERVICE_ACCOUNT:
            return organization_project_service_account()
