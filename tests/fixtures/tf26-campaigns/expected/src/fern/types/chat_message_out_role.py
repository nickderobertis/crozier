

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ChatMessageOutRole(enum.StrEnum):
    USER = "user"
    ASSISTANT = "assistant"

    def visit(self, user: typing.Callable[[], T_Result], assistant: typing.Callable[[], T_Result]) -> T_Result:
        if self is ChatMessageOutRole.USER:
            return user()
        if self is ChatMessageOutRole.ASSISTANT:
            return assistant()
