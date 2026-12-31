

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetNfTsRequestOrder(enum.StrEnum):
    DESC = "DESC"
    ASC = "ASC"

    def visit(self, desc: typing.Callable[[], T_Result], asc: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetNfTsRequestOrder.DESC:
            return desc()
        if self is GetNfTsRequestOrder.ASC:
            return asc()
