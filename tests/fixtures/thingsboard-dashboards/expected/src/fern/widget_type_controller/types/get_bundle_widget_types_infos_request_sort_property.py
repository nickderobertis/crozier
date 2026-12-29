

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetBundleWidgetTypesInfosRequestSortProperty(enum.StrEnum):
    CREATED_TIME = "createdTime"
    NAME = "name"
    DEPRECATED = "deprecated"
    TENANT_ID = "tenantId"

    def visit(
        self,
        created_time: typing.Callable[[], T_Result],
        name: typing.Callable[[], T_Result],
        deprecated: typing.Callable[[], T_Result],
        tenant_id: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetBundleWidgetTypesInfosRequestSortProperty.CREATED_TIME:
            return created_time()
        if self is GetBundleWidgetTypesInfosRequestSortProperty.NAME:
            return name()
        if self is GetBundleWidgetTypesInfosRequestSortProperty.DEPRECATED:
            return deprecated()
        if self is GetBundleWidgetTypesInfosRequestSortProperty.TENANT_ID:
            return tenant_id()
