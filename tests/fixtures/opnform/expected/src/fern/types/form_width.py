

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FormWidth(enum.StrEnum):
    CENTERED = "centered"
    FULL = "full"

    def visit(self, centered: typing.Callable[[], T_Result], full: typing.Callable[[], T_Result]) -> T_Result:
        if self is FormWidth.CENTERED:
            return centered()
        if self is FormWidth.FULL:
            return full()
