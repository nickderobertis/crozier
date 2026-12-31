

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TriggerEventKind(enum.StrEnum):
    TRIGGER = "trigger"

    def visit(self, trigger: typing.Callable[[], T_Result]) -> T_Result:
        if self is TriggerEventKind.TRIGGER:
            return trigger()
