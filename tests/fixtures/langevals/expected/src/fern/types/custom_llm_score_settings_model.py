

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CustomLlmScoreSettingsModel(enum.StrEnum):
    """
    The model to use for evaluation
    """

    OPENAI_GPT35TURBO = "openai/gpt-3.5-turbo"
    OPENAI_GPT35TURBO0125 = "openai/gpt-3.5-turbo-0125"
    OPENAI_GPT35TURBO1106 = "openai/gpt-3.5-turbo-1106"
    OPENAI_GPT4O = "openai/gpt-4o"
    OPENAI_GPT4TURBO = "openai/gpt-4-turbo"
    OPENAI_GPT40125PREVIEW = "openai/gpt-4-0125-preview"
    OPENAI_GPT41106PREVIEW = "openai/gpt-4-1106-preview"
    AZURE_GPT35TURBO1106 = "azure/gpt-35-turbo-1106"
    AZURE_GPT4TURBO20240409 = "azure/gpt-4-turbo-2024-04-09"
    AZURE_GPT41106PREVIEW = "azure/gpt-4-1106-preview"
    GROQ_LLAMA370B8192 = "groq/llama3-70b-8192"
    GROQ_LLAMA38B8192 = "groq/llama3-8b-8192"
    ANTHROPIC_CLAUDE3HAIKU20240307 = "anthropic/claude-3-haiku-20240307"
    ANTHROPIC_CLAUDE3SONNET20240229 = "anthropic/claude-3-sonnet-20240229"
    ANTHROPIC_CLAUDE3OPUS20240229 = "anthropic/claude-3-opus-20240229"

    def visit(
        self,
        openai_gpt35turbo: typing.Callable[[], T_Result],
        openai_gpt35turbo0125: typing.Callable[[], T_Result],
        openai_gpt35turbo1106: typing.Callable[[], T_Result],
        openai_gpt4o: typing.Callable[[], T_Result],
        openai_gpt4turbo: typing.Callable[[], T_Result],
        openai_gpt40125preview: typing.Callable[[], T_Result],
        openai_gpt41106preview: typing.Callable[[], T_Result],
        azure_gpt35turbo1106: typing.Callable[[], T_Result],
        azure_gpt4turbo20240409: typing.Callable[[], T_Result],
        azure_gpt41106preview: typing.Callable[[], T_Result],
        groq_llama370b8192: typing.Callable[[], T_Result],
        groq_llama38b8192: typing.Callable[[], T_Result],
        anthropic_claude3haiku20240307: typing.Callable[[], T_Result],
        anthropic_claude3sonnet20240229: typing.Callable[[], T_Result],
        anthropic_claude3opus20240229: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CustomLlmScoreSettingsModel.OPENAI_GPT35TURBO:
            return openai_gpt35turbo()
        if self is CustomLlmScoreSettingsModel.OPENAI_GPT35TURBO0125:
            return openai_gpt35turbo0125()
        if self is CustomLlmScoreSettingsModel.OPENAI_GPT35TURBO1106:
            return openai_gpt35turbo1106()
        if self is CustomLlmScoreSettingsModel.OPENAI_GPT4O:
            return openai_gpt4o()
        if self is CustomLlmScoreSettingsModel.OPENAI_GPT4TURBO:
            return openai_gpt4turbo()
        if self is CustomLlmScoreSettingsModel.OPENAI_GPT40125PREVIEW:
            return openai_gpt40125preview()
        if self is CustomLlmScoreSettingsModel.OPENAI_GPT41106PREVIEW:
            return openai_gpt41106preview()
        if self is CustomLlmScoreSettingsModel.AZURE_GPT35TURBO1106:
            return azure_gpt35turbo1106()
        if self is CustomLlmScoreSettingsModel.AZURE_GPT4TURBO20240409:
            return azure_gpt4turbo20240409()
        if self is CustomLlmScoreSettingsModel.AZURE_GPT41106PREVIEW:
            return azure_gpt41106preview()
        if self is CustomLlmScoreSettingsModel.GROQ_LLAMA370B8192:
            return groq_llama370b8192()
        if self is CustomLlmScoreSettingsModel.GROQ_LLAMA38B8192:
            return groq_llama38b8192()
        if self is CustomLlmScoreSettingsModel.ANTHROPIC_CLAUDE3HAIKU20240307:
            return anthropic_claude3haiku20240307()
        if self is CustomLlmScoreSettingsModel.ANTHROPIC_CLAUDE3SONNET20240229:
            return anthropic_claude3sonnet20240229()
        if self is CustomLlmScoreSettingsModel.ANTHROPIC_CLAUDE3OPUS20240229:
            return anthropic_claude3opus20240229()
