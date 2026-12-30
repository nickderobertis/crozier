

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class LibraryListTracksRequestOrder(enum.StrEnum):
    ASC = "asc"
    DESC = "desc"

    def visit(self, asc: typing.Callable[[], T_Result], desc: typing.Callable[[], T_Result]) -> T_Result:
        if self is LibraryListTracksRequestOrder.ASC:
            return asc()
        if self is LibraryListTracksRequestOrder.DESC:
            return desc()
