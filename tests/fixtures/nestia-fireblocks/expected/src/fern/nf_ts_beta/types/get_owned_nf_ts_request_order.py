

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetOwnedNfTsRequestOrder(enum.StrEnum):
    DESC = "DESC"
    ASC = "ASC"

    def visit(self, desc: typing.Callable[[], T_Result], asc: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetOwnedNfTsRequestOrder.DESC:
            return desc()
        if self is GetOwnedNfTsRequestOrder.ASC:
            return asc()
