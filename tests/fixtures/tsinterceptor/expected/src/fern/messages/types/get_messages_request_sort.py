

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetMessagesRequestSort(enum.StrEnum):
    ASC = "asc"
    DESC = "desc"

    def visit(self, asc: typing.Callable[[], T_Result], desc: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetMessagesRequestSort.ASC:
            return asc()
        if self is GetMessagesRequestSort.DESC:
            return desc()
