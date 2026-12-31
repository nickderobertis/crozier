

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostApiAiModelsRequestProvider(enum.StrEnum):
    OPENAI = "openai"
    ANTHROPIC = "anthropic"
    CUSTOM = "custom"

    def visit(
        self,
        openai: typing.Callable[[], T_Result],
        anthropic: typing.Callable[[], T_Result],
        custom: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PostApiAiModelsRequestProvider.OPENAI:
            return openai()
        if self is PostApiAiModelsRequestProvider.ANTHROPIC:
            return anthropic()
        if self is PostApiAiModelsRequestProvider.CUSTOM:
            return custom()
