

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetWidgetsBundlesRequestSortProperty(enum.StrEnum):
    CREATED_TIME = "createdTime"
    TITLE = "title"
    TENANT_ID = "tenantId"

    def visit(
        self,
        created_time: typing.Callable[[], T_Result],
        title: typing.Callable[[], T_Result],
        tenant_id: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetWidgetsBundlesRequestSortProperty.CREATED_TIME:
            return created_time()
        if self is GetWidgetsBundlesRequestSortProperty.TITLE:
            return title()
        if self is GetWidgetsBundlesRequestSortProperty.TENANT_ID:
            return tenant_id()
