

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MemoryType(enum.StrEnum):
    """
    Memory type
    """

    ON_THIS_DAY = "on_this_day"
    BIRTHDAY = "birthday"

    def visit(self, on_this_day: typing.Callable[[], T_Result], birthday: typing.Callable[[], T_Result]) -> T_Result:
        if self is MemoryType.ON_THIS_DAY:
            return on_this_day()
        if self is MemoryType.BIRTHDAY:
            return birthday()
