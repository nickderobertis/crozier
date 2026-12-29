

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SupportedLlmModelNames(enum.StrEnum):
    GPT4O = "GPT_4O"
    GPT4O_MINI = "GPT_4O_MINI"
    GPT41 = "GPT_4_1"
    GPT41NANO = "GPT_4_1_NANO"
    GPT41MINI = "GPT_4_1_MINI"
    AZURE_OPENAI_GPT4O = "AZURE_OPENAI_GPT_4O"
    AZURE_OPENAI_GPT4O_MINI = "AZURE_OPENAI_GPT_4O_MINI"
    AZURE_OPENAI_GPT41 = "AZURE_OPENAI_GPT_4_1"
    AZURE_OPENAI_GPT41MINI = "AZURE_OPENAI_GPT_4_1_MINI"
    AZURE_OPENAI_GPT41NANO = "AZURE_OPENAI_GPT_4_1_NANO"
    CLAUDE35SONNET = "CLAUDE_3_5_SONNET"
    CLAUDE45SONNET = "CLAUDE_4_5_SONNET"
    BEDROCK_CLAUDE35SONNET_V1 = "BEDROCK_CLAUDE_3_5_SONNET_V1"
    BEDROCK_CLAUDE35SONNET_V2 = "BEDROCK_CLAUDE_3_5_SONNET_V2"
    VERTEX_AI_CLAUDE35SONNET_V2 = "VERTEX_AI_CLAUDE_3_5_SONNET_V2"

    def visit(
        self,
        gpt4o: typing.Callable[[], T_Result],
        gpt4o_mini: typing.Callable[[], T_Result],
        gpt41: typing.Callable[[], T_Result],
        gpt41nano: typing.Callable[[], T_Result],
        gpt41mini: typing.Callable[[], T_Result],
        azure_openai_gpt4o: typing.Callable[[], T_Result],
        azure_openai_gpt4o_mini: typing.Callable[[], T_Result],
        azure_openai_gpt41: typing.Callable[[], T_Result],
        azure_openai_gpt41mini: typing.Callable[[], T_Result],
        azure_openai_gpt41nano: typing.Callable[[], T_Result],
        claude35sonnet: typing.Callable[[], T_Result],
        claude45sonnet: typing.Callable[[], T_Result],
        bedrock_claude35sonnet_v1: typing.Callable[[], T_Result],
        bedrock_claude35sonnet_v2: typing.Callable[[], T_Result],
        vertex_ai_claude35sonnet_v2: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SupportedLlmModelNames.GPT4O:
            return gpt4o()
        if self is SupportedLlmModelNames.GPT4O_MINI:
            return gpt4o_mini()
        if self is SupportedLlmModelNames.GPT41:
            return gpt41()
        if self is SupportedLlmModelNames.GPT41NANO:
            return gpt41nano()
        if self is SupportedLlmModelNames.GPT41MINI:
            return gpt41mini()
        if self is SupportedLlmModelNames.AZURE_OPENAI_GPT4O:
            return azure_openai_gpt4o()
        if self is SupportedLlmModelNames.AZURE_OPENAI_GPT4O_MINI:
            return azure_openai_gpt4o_mini()
        if self is SupportedLlmModelNames.AZURE_OPENAI_GPT41:
            return azure_openai_gpt41()
        if self is SupportedLlmModelNames.AZURE_OPENAI_GPT41MINI:
            return azure_openai_gpt41mini()
        if self is SupportedLlmModelNames.AZURE_OPENAI_GPT41NANO:
            return azure_openai_gpt41nano()
        if self is SupportedLlmModelNames.CLAUDE35SONNET:
            return claude35sonnet()
        if self is SupportedLlmModelNames.CLAUDE45SONNET:
            return claude45sonnet()
        if self is SupportedLlmModelNames.BEDROCK_CLAUDE35SONNET_V1:
            return bedrock_claude35sonnet_v1()
        if self is SupportedLlmModelNames.BEDROCK_CLAUDE35SONNET_V2:
            return bedrock_claude35sonnet_v2()
        if self is SupportedLlmModelNames.VERTEX_AI_CLAUDE35SONNET_V2:
            return vertex_ai_claude35sonnet_v2()
