

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PublicModelName(enum.StrEnum):
    """
    Public model names.
    """

    OPENAI_GPT4O = "openai-gpt-4o"
    OPENAI_GPT4O_MINI = "openai-gpt-4o-mini"
    OPENAI_GPT41 = "openai-gpt-4-1"
    OPENAI_GPT41MINI = "openai-gpt-4-1-mini"
    OPENAI_GPT41NANO = "openai-gpt-4-1-nano"
    OPENAI_GPT5 = "openai-gpt-5"
    OPENAI_GPT5MINI = "openai-gpt-5-mini"
    OPENAI_GPT5NANO = "openai-gpt-5-nano"
    OPENAI_TEXT_EMBEDDING3LARGE = "openai-text-embedding-3-large"
    OPENAI_TEXT_EMBEDDING3SMALL = "openai-text-embedding-3-small"
    OPENAI_WHISPER1 = "openai-whisper-1"
    ANTHROPIC_SONNET35 = "anthropic-sonnet-3.5"
    ANTHROPIC_SONNET35V2 = "anthropic-sonnet-3.5-v2"
    ANTHROPIC_SONNET37 = "anthropic-sonnet-3.7"
    ANTHROPIC_SONNET40 = "anthropic-sonnet-4.0"
    ANTHROPIC_SONNET45 = "anthropic-sonnet-4.5"
    ANTHROPIC_HAIKU35 = "anthropic-haiku-3.5"
    ANTHROPIC_HAIKU45 = "anthropic-haiku-4.5"
    GEMINI25FLASH = "gemini-2.5-flash"
    GEMINI30PRO = "gemini-3.0-pro"
    GEMINI25PRO = "gemini-2.5-pro"
    GEMINI20FLASH = "gemini-2.0-flash"
    GEMINI20FLASH_LITE = "gemini-2.0-flash-lite"
    GEMINI25FLASH_LITE = "gemini-2.5-flash-lite"
    GEMINI15FLASH = "gemini-1.5-flash"
    GEMINI15PRO = "gemini-1.5-pro"

    def visit(
        self,
        openai_gpt4o: typing.Callable[[], T_Result],
        openai_gpt4o_mini: typing.Callable[[], T_Result],
        openai_gpt41: typing.Callable[[], T_Result],
        openai_gpt41mini: typing.Callable[[], T_Result],
        openai_gpt41nano: typing.Callable[[], T_Result],
        openai_gpt5: typing.Callable[[], T_Result],
        openai_gpt5mini: typing.Callable[[], T_Result],
        openai_gpt5nano: typing.Callable[[], T_Result],
        openai_text_embedding3large: typing.Callable[[], T_Result],
        openai_text_embedding3small: typing.Callable[[], T_Result],
        openai_whisper1: typing.Callable[[], T_Result],
        anthropic_sonnet35: typing.Callable[[], T_Result],
        anthropic_sonnet35v2: typing.Callable[[], T_Result],
        anthropic_sonnet37: typing.Callable[[], T_Result],
        anthropic_sonnet40: typing.Callable[[], T_Result],
        anthropic_sonnet45: typing.Callable[[], T_Result],
        anthropic_haiku35: typing.Callable[[], T_Result],
        anthropic_haiku45: typing.Callable[[], T_Result],
        gemini25flash: typing.Callable[[], T_Result],
        gemini30pro: typing.Callable[[], T_Result],
        gemini25pro: typing.Callable[[], T_Result],
        gemini20flash: typing.Callable[[], T_Result],
        gemini20flash_lite: typing.Callable[[], T_Result],
        gemini25flash_lite: typing.Callable[[], T_Result],
        gemini15flash: typing.Callable[[], T_Result],
        gemini15pro: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PublicModelName.OPENAI_GPT4O:
            return openai_gpt4o()
        if self is PublicModelName.OPENAI_GPT4O_MINI:
            return openai_gpt4o_mini()
        if self is PublicModelName.OPENAI_GPT41:
            return openai_gpt41()
        if self is PublicModelName.OPENAI_GPT41MINI:
            return openai_gpt41mini()
        if self is PublicModelName.OPENAI_GPT41NANO:
            return openai_gpt41nano()
        if self is PublicModelName.OPENAI_GPT5:
            return openai_gpt5()
        if self is PublicModelName.OPENAI_GPT5MINI:
            return openai_gpt5mini()
        if self is PublicModelName.OPENAI_GPT5NANO:
            return openai_gpt5nano()
        if self is PublicModelName.OPENAI_TEXT_EMBEDDING3LARGE:
            return openai_text_embedding3large()
        if self is PublicModelName.OPENAI_TEXT_EMBEDDING3SMALL:
            return openai_text_embedding3small()
        if self is PublicModelName.OPENAI_WHISPER1:
            return openai_whisper1()
        if self is PublicModelName.ANTHROPIC_SONNET35:
            return anthropic_sonnet35()
        if self is PublicModelName.ANTHROPIC_SONNET35V2:
            return anthropic_sonnet35v2()
        if self is PublicModelName.ANTHROPIC_SONNET37:
            return anthropic_sonnet37()
        if self is PublicModelName.ANTHROPIC_SONNET40:
            return anthropic_sonnet40()
        if self is PublicModelName.ANTHROPIC_SONNET45:
            return anthropic_sonnet45()
        if self is PublicModelName.ANTHROPIC_HAIKU35:
            return anthropic_haiku35()
        if self is PublicModelName.ANTHROPIC_HAIKU45:
            return anthropic_haiku45()
        if self is PublicModelName.GEMINI25FLASH:
            return gemini25flash()
        if self is PublicModelName.GEMINI30PRO:
            return gemini30pro()
        if self is PublicModelName.GEMINI25PRO:
            return gemini25pro()
        if self is PublicModelName.GEMINI20FLASH:
            return gemini20flash()
        if self is PublicModelName.GEMINI20FLASH_LITE:
            return gemini20flash_lite()
        if self is PublicModelName.GEMINI25FLASH_LITE:
            return gemini25flash_lite()
        if self is PublicModelName.GEMINI15FLASH:
            return gemini15flash()
        if self is PublicModelName.GEMINI15PRO:
            return gemini15pro()
