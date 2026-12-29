

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventHookReactMaxReachedType(enum.StrEnum):
    HOOK_REACT_MAX_REACHED = "hook.react.max_reached"

    def visit(self, hook_react_max_reached: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventHookReactMaxReachedType.HOOK_REACT_MAX_REACHED:
            return hook_react_max_reached()
