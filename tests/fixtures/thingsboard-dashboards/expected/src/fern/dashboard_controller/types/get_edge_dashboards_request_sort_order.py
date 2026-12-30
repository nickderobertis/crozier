

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetEdgeDashboardsRequestSortOrder(enum.StrEnum):
    ASC = "ASC"
    DESC = "DESC"

    def visit(self, asc: typing.Callable[[], T_Result], desc: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetEdgeDashboardsRequestSortOrder.ASC:
            return asc()
        if self is GetEdgeDashboardsRequestSortOrder.DESC:
            return desc()
