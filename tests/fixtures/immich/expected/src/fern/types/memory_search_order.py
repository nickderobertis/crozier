

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MemorySearchOrder(enum.StrEnum):
    """
    Sort order
    """

    ASC = "asc"
    DESC = "desc"
    RANDOM = "random"

    def visit(
        self,
        asc: typing.Callable[[], T_Result],
        desc: typing.Callable[[], T_Result],
        random: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MemorySearchOrder.ASC:
            return asc()
        if self is MemorySearchOrder.DESC:
            return desc()
        if self is MemorySearchOrder.RANDOM:
            return random()
