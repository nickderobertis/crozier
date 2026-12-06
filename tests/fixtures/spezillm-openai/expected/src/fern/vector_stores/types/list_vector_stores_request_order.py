

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ListVectorStoresRequestOrder(enum.StrEnum):
    ASC = "asc"
    DESC = "desc"

    def visit(self, asc: typing.Callable[[], T_Result], desc: typing.Callable[[], T_Result]) -> T_Result:
        if self is ListVectorStoresRequestOrder.ASC:
            return asc()
        if self is ListVectorStoresRequestOrder.DESC:
            return desc()
