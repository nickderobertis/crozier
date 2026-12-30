

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class DepositsListRequestSortOrder(enum.StrEnum):
    """
    Sort direction: ascending or descending
    """

    ASC = "asc"
    DESC = "desc"

    def visit(self, asc: typing.Callable[[], T_Result], desc: typing.Callable[[], T_Result]) -> T_Result:
        if self is DepositsListRequestSortOrder.ASC:
            return asc()
        if self is DepositsListRequestSortOrder.DESC:
            return desc()
