

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetResourcesRequestSortProperty(enum.StrEnum):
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
        if self is GetResourcesRequestSortProperty.CREATED_TIME:
            return created_time()
        if self is GetResourcesRequestSortProperty.TITLE:
            return title()
        if self is GetResourcesRequestSortProperty.RESOURCE_TYPE:
            return resource_type()
        if self is GetResourcesRequestSortProperty.TENANT_ID:
            return tenant_id()
