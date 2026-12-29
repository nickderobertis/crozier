

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RagasSettingsModel(enum.StrEnum):
    """
    The model to use for evaluation.
    """

    OPENAI_GPT35TURBO1106 = "openai/gpt-3.5-turbo-1106"
    OPENAI_GPT35TURBO0125 = "openai/gpt-3.5-turbo-0125"
    OPENAI_GPT35TURBO16K = "openai/gpt-3.5-turbo-16k"
    OPENAI_GPT41106PREVIEW = "openai/gpt-4-1106-preview"
    OPENAI_GPT40125PREVIEW = "openai/gpt-4-0125-preview"
    OPENAI_GPT4O = "openai/gpt-4o"
    AZURE_GPT35TURBO1106 = "azure/gpt-35-turbo-1106"
    AZURE_GPT35TURBO16K = "azure/gpt-35-turbo-16k"
    AZURE_GPT41106PREVIEW = "azure/gpt-4-1106-preview"
    ANTHROPIC_CLAUDE3HAIKU20240307 = "anthropic/claude-3-haiku-20240307"

    def visit(
        self,
        openai_gpt35turbo1106: typing.Callable[[], T_Result],
        openai_gpt35turbo0125: typing.Callable[[], T_Result],
        openai_gpt35turbo16k: typing.Callable[[], T_Result],
        openai_gpt41106preview: typing.Callable[[], T_Result],
        openai_gpt40125preview: typing.Callable[[], T_Result],
        openai_gpt4o: typing.Callable[[], T_Result],
        azure_gpt35turbo1106: typing.Callable[[], T_Result],
        azure_gpt35turbo16k: typing.Callable[[], T_Result],
        azure_gpt41106preview: typing.Callable[[], T_Result],
        anthropic_claude3haiku20240307: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RagasSettingsModel.OPENAI_GPT35TURBO1106:
            return openai_gpt35turbo1106()
        if self is RagasSettingsModel.OPENAI_GPT35TURBO0125:
            return openai_gpt35turbo0125()
        if self is RagasSettingsModel.OPENAI_GPT35TURBO16K:
            return openai_gpt35turbo16k()
        if self is RagasSettingsModel.OPENAI_GPT41106PREVIEW:
            return openai_gpt41106preview()
        if self is RagasSettingsModel.OPENAI_GPT40125PREVIEW:
            return openai_gpt40125preview()
        if self is RagasSettingsModel.OPENAI_GPT4O:
            return openai_gpt4o()
        if self is RagasSettingsModel.AZURE_GPT35TURBO1106:
            return azure_gpt35turbo1106()
        if self is RagasSettingsModel.AZURE_GPT35TURBO16K:
            return azure_gpt35turbo16k()
        if self is RagasSettingsModel.AZURE_GPT41106PREVIEW:
            return azure_gpt41106preview()
        if self is RagasSettingsModel.ANTHROPIC_CLAUDE3HAIKU20240307:
            return anthropic_claude3haiku20240307()
