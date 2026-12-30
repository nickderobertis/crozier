

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SeekPaginationDir(enum.StrEnum):
    """
    Sort direction.
    """

    ASC = "asc"
    DESC = "desc"

    def visit(self, asc: typing.Callable[[], T_Result], desc: typing.Callable[[], T_Result]) -> T_Result:
        if self is SeekPaginationDir.ASC:
            return asc()
        if self is SeekPaginationDir.DESC:
            return desc()
