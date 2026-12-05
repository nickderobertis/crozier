

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ListVectorStoreFilesRequestOrder(enum.StrEnum):
    ASC = "asc"
    DESC = "desc"

    def visit(self, asc: typing.Callable[[], T_Result], desc: typing.Callable[[], T_Result]) -> T_Result:
        if self is ListVectorStoreFilesRequestOrder.ASC:
            return asc()
        if self is ListVectorStoreFilesRequestOrder.DESC:
            return desc()
