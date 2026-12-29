

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetCustomerDashboardsRequestSortProperty(enum.StrEnum):
    CREATED_TIME = "createdTime"
    TITLE = "title"

    def visit(self, created_time: typing.Callable[[], T_Result], title: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetCustomerDashboardsRequestSortProperty.CREATED_TIME:
            return created_time()
        if self is GetCustomerDashboardsRequestSortProperty.TITLE:
            return title()
