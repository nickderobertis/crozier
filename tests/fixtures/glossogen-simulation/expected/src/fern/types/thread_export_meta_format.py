

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ThreadExportMetaFormat(enum.StrEnum):
    ANTHROPIC_MESSAGES = "anthropic_messages"
    OPENAI_CHAT = "openai_chat"

    def visit(
        self, anthropic_messages: typing.Callable[[], T_Result], openai_chat: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is ThreadExportMetaFormat.ANTHROPIC_MESSAGES:
            return anthropic_messages()
        if self is ThreadExportMetaFormat.OPENAI_CHAT:
            return openai_chat()
