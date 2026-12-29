

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventHookReactMaxReachedPropertiesPhase(enum.StrEnum):
    PRE = "pre"
    POST = "post"

    def visit(self, pre: typing.Callable[[], T_Result], post: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventHookReactMaxReachedPropertiesPhase.PRE:
            return pre()
        if self is EventHookReactMaxReachedPropertiesPhase.POST:
            return post()
