

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetRequestOrder(enum.StrEnum):
    ASC = "ASC"
    DESC = "DESC"

    def visit(self, asc: typing.Callable[[], T_Result], desc: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetRequestOrder.ASC:
            return asc()
        if self is GetRequestOrder.DESC:
            return desc()
