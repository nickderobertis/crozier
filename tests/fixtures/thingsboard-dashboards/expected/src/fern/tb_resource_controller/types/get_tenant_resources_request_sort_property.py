

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetTenantResourcesRequestSortProperty(enum.StrEnum):
    CREATED_TIME = "createdTime"
    TITLE = "title"
    RESOURCE_TYPE = "resourceType"
    TENANT_ID = "tenantId"

    def visit(
        self,
        created_time: typing.Callable[[], T_Result],
        title: typing.Callable[[], T_Result],
        resource_type: typing.Callable[[], T_Result],
        tenant_id: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetTenantResourcesRequestSortProperty.CREATED_TIME:
            return created_time()
        if self is GetTenantResourcesRequestSortProperty.TITLE:
            return title()
        if self is GetTenantResourcesRequestSortProperty.RESOURCE_TYPE:
            return resource_type()
        if self is GetTenantResourcesRequestSortProperty.TENANT_ID:
            return tenant_id()
