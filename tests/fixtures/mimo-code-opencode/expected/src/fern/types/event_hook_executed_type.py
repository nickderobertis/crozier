

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventHookExecutedType(enum.StrEnum):
    HOOK_EXECUTED = "hook.executed"

    def visit(self, hook_executed: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventHookExecutedType.HOOK_EXECUTED:
            return hook_executed()
