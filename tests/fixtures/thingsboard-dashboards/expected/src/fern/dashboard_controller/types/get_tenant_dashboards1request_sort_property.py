

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetTenantDashboards1RequestSortProperty(enum.StrEnum):
    CREATED_TIME = "createdTime"
    TITLE = "title"

    def visit(self, created_time: typing.Callable[[], T_Result], title: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetTenantDashboards1RequestSortProperty.CREATED_TIME:
            return created_time()
        if self is GetTenantDashboards1RequestSortProperty.TITLE:
            return title()
