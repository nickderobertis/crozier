

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ViewType(enum.StrEnum):
    FULL = "FULL"
    SIMPLE = "SIMPLE"

    def visit(self, full: typing.Callable[[], T_Result], simple: typing.Callable[[], T_Result]) -> T_Result:
        if self is ViewType.FULL:
            return full()
        if self is ViewType.SIMPLE:
            return simple()
