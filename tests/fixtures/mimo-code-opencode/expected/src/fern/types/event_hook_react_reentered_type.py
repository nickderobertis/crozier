

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventHookReactReenteredType(enum.StrEnum):
    HOOK_REACT_REENTERED = "hook.react.reentered"

    def visit(self, hook_react_reentered: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventHookReactReenteredType.HOOK_REACT_REENTERED:
            return hook_react_reentered()
