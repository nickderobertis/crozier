

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeResponseCreateParamsConversationOne(enum.StrEnum):
    AUTO = "auto"
    NONE = "none"

    def visit(self, auto: typing.Callable[[], T_Result], none: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeResponseCreateParamsConversationOne.AUTO:
            return auto()
        if self is RealtimeResponseCreateParamsConversationOne.NONE:
            return none()
