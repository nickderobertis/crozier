

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProjectServiceAccountDeleteResponseObject(enum.StrEnum):
    ORGANIZATION_PROJECT_SERVICE_ACCOUNT_DELETED = "organization.project.service_account.deleted"

    def visit(self, organization_project_service_account_deleted: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProjectServiceAccountDeleteResponseObject.ORGANIZATION_PROJECT_SERVICE_ACCOUNT_DELETED:
            return organization_project_service_account_deleted()
