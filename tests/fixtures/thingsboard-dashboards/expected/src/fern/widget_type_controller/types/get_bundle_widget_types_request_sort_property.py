

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetBundleWidgetTypesRequestSortProperty(enum.StrEnum):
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
        if self is GetBundleWidgetTypesRequestSortProperty.CREATED_TIME:
            return created_time()
        if self is GetBundleWidgetTypesRequestSortProperty.NAME:
            return name()
        if self is GetBundleWidgetTypesRequestSortProperty.DEPRECATED:
            return deprecated()
        if self is GetBundleWidgetTypesRequestSortProperty.TENANT_ID:
            return tenant_id()
