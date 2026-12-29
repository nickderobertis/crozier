

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AnthropicMessageRole(enum.StrEnum):
    USER = "user"
    ASSISTANT = "assistant"
    SYSTEM = "system"

    def visit(
        self,
        user: typing.Callable[[], T_Result],
        assistant: typing.Callable[[], T_Result],
        system: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AnthropicMessageRole.USER:
            return user()
        if self is AnthropicMessageRole.ASSISTANT:
            return assistant()
        if self is AnthropicMessageRole.SYSTEM:
            return system()
