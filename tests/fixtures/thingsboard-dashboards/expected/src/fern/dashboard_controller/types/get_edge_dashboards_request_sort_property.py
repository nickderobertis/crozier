

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetEdgeDashboardsRequestSortProperty(enum.StrEnum):
    CREATED_TIME = "createdTime"
    TITLE = "title"

    def visit(self, created_time: typing.Callable[[], T_Result], title: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetEdgeDashboardsRequestSortProperty.CREATED_TIME:
            return created_time()
        if self is GetEdgeDashboardsRequestSortProperty.TITLE:
            return title()
