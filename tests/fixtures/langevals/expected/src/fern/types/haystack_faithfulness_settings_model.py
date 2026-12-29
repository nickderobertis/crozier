

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HaystackFaithfulnessSettingsModel(enum.StrEnum):
    """
    The model to use for evaluation.
    """

    OPENAI_GPT35TURBO0125 = "openai/gpt-3.5-turbo-0125"
    OPENAI_GPT35TURBO1106 = "openai/gpt-3.5-turbo-1106"
    OPENAI_GPT4O = "openai/gpt-4o"
    AZURE_GPT35TURBO1106 = "azure/gpt-35-turbo-1106"
    ANTHROPIC_CLAUDE3HAIKU20240307 = "anthropic/claude-3-haiku-20240307"

    def visit(
        self,
        openai_gpt35turbo0125: typing.Callable[[], T_Result],
        openai_gpt35turbo1106: typing.Callable[[], T_Result],
        openai_gpt4o: typing.Callable[[], T_Result],
        azure_gpt35turbo1106: typing.Callable[[], T_Result],
        anthropic_claude3haiku20240307: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HaystackFaithfulnessSettingsModel.OPENAI_GPT35TURBO0125:
            return openai_gpt35turbo0125()
        if self is HaystackFaithfulnessSettingsModel.OPENAI_GPT35TURBO1106:
            return openai_gpt35turbo1106()
        if self is HaystackFaithfulnessSettingsModel.OPENAI_GPT4O:
            return openai_gpt4o()
        if self is HaystackFaithfulnessSettingsModel.AZURE_GPT35TURBO1106:
            return azure_gpt35turbo1106()
        if self is HaystackFaithfulnessSettingsModel.ANTHROPIC_CLAUDE3HAIKU20240307:
            return anthropic_claude3haiku20240307()
