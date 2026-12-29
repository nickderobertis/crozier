

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AnthropicMessageRole(enum.StrEnum):
    USER = "user"
    ASSISTANT = "assistant"

    def visit(self, user: typing.Callable[[], T_Result], assistant: typing.Callable[[], T_Result]) -> T_Result:
        if self is AnthropicMessageRole.USER:
            return user()
        if self is AnthropicMessageRole.ASSISTANT:
            return assistant()
