

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostApiAiTestRequestProvider(enum.StrEnum):
    OPENAI = "openai"
    ANTHROPIC = "anthropic"
    CUSTOM = "custom"

    def visit(
        self,
        openai: typing.Callable[[], T_Result],
        anthropic: typing.Callable[[], T_Result],
        custom: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PostApiAiTestRequestProvider.OPENAI:
            return openai()
        if self is PostApiAiTestRequestProvider.ANTHROPIC:
            return anthropic()
        if self is PostApiAiTestRequestProvider.CUSTOM:
            return custom()
