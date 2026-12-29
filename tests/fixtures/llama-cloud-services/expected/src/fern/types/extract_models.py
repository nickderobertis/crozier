

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ExtractModels(enum.StrEnum):
    """
    Extract model options.
    """

    OPENAI_GPT41 = "openai-gpt-4-1"
    OPENAI_GPT41MINI = "openai-gpt-4-1-mini"
    OPENAI_GPT41NANO = "openai-gpt-4-1-nano"
    OPENAI_GPT5 = "openai-gpt-5"
    OPENAI_GPT5MINI = "openai-gpt-5-mini"
    GEMINI20FLASH = "gemini-2.0-flash"
    GEMINI25FLASH = "gemini-2.5-flash"
    GEMINI25FLASH_LITE = "gemini-2.5-flash-lite"
    GEMINI25PRO = "gemini-2.5-pro"
    OPENAI_GPT4O = "openai-gpt-4o"
    OPENAI_GPT4O_MINI = "openai-gpt-4o-mini"

    def visit(
        self,
        openai_gpt41: typing.Callable[[], T_Result],
        openai_gpt41mini: typing.Callable[[], T_Result],
        openai_gpt41nano: typing.Callable[[], T_Result],
        openai_gpt5: typing.Callable[[], T_Result],
        openai_gpt5mini: typing.Callable[[], T_Result],
        gemini20flash: typing.Callable[[], T_Result],
        gemini25flash: typing.Callable[[], T_Result],
        gemini25flash_lite: typing.Callable[[], T_Result],
        gemini25pro: typing.Callable[[], T_Result],
        openai_gpt4o: typing.Callable[[], T_Result],
        openai_gpt4o_mini: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ExtractModels.OPENAI_GPT41:
            return openai_gpt41()
        if self is ExtractModels.OPENAI_GPT41MINI:
            return openai_gpt41mini()
        if self is ExtractModels.OPENAI_GPT41NANO:
            return openai_gpt41nano()
        if self is ExtractModels.OPENAI_GPT5:
            return openai_gpt5()
        if self is ExtractModels.OPENAI_GPT5MINI:
            return openai_gpt5mini()
        if self is ExtractModels.GEMINI20FLASH:
            return gemini20flash()
        if self is ExtractModels.GEMINI25FLASH:
            return gemini25flash()
        if self is ExtractModels.GEMINI25FLASH_LITE:
            return gemini25flash_lite()
        if self is ExtractModels.GEMINI25PRO:
            return gemini25pro()
        if self is ExtractModels.OPENAI_GPT4O:
            return openai_gpt4o()
        if self is ExtractModels.OPENAI_GPT4O_MINI:
            return openai_gpt4o_mini()
