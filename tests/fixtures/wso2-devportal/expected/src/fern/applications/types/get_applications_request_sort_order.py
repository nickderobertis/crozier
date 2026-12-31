

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApplicationsRequestSortOrder(enum.StrEnum):
    ASC = "asc"
    DESC = "desc"

    def visit(self, asc: typing.Callable[[], T_Result], desc: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetApplicationsRequestSortOrder.ASC:
            return asc()
        if self is GetApplicationsRequestSortOrder.DESC:
            return desc()
