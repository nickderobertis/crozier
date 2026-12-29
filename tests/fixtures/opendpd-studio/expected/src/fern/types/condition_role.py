

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ConditionRole(enum.StrEnum):
    SOURCE = "source"
    TARGET = "target"

    def visit(self, source: typing.Callable[[], T_Result], target: typing.Callable[[], T_Result]) -> T_Result:
        if self is ConditionRole.SOURCE:
            return source()
        if self is ConditionRole.TARGET:
            return target()
