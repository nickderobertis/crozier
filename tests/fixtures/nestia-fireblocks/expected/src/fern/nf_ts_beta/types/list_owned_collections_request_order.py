

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ListOwnedCollectionsRequestOrder(enum.StrEnum):
    DESC = "DESC"
    ASC = "ASC"

    def visit(self, desc: typing.Callable[[], T_Result], asc: typing.Callable[[], T_Result]) -> T_Result:
        if self is ListOwnedCollectionsRequestOrder.DESC:
            return desc()
        if self is ListOwnedCollectionsRequestOrder.ASC:
            return asc()
