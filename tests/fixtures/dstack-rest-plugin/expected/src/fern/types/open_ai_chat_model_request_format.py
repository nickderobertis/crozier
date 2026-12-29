

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OpenAiChatModelRequestFormat(enum.StrEnum):
    """
    The serving format. Must be set to `openai`
    """

    OPENAI = "openai"

    def visit(self, openai: typing.Callable[[], T_Result]) -> T_Result:
        if self is OpenAiChatModelRequestFormat.OPENAI:
            return openai()
