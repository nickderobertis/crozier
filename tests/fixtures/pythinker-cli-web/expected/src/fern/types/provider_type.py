

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProviderType(enum.StrEnum):
    PYTHINKER = "pythinker"
    OPENAI_LEGACY = "openai_legacy"
    OPENAI_RESPONSES = "openai_responses"
    ANTHROPIC = "anthropic"
    GOOGLE_GENAI = "google_genai"
    GEMINI = "gemini"
    VERTEXAI = "vertexai"
    ECHO = "_echo"
    SCRIPTED_ECHO = "_scripted_echo"
    CHAOS = "_chaos"

    def visit(
        self,
        pythinker: typing.Callable[[], T_Result],
        openai_legacy: typing.Callable[[], T_Result],
        openai_responses: typing.Callable[[], T_Result],
        anthropic: typing.Callable[[], T_Result],
        google_genai: typing.Callable[[], T_Result],
        gemini: typing.Callable[[], T_Result],
        vertexai: typing.Callable[[], T_Result],
        echo: typing.Callable[[], T_Result],
        scripted_echo: typing.Callable[[], T_Result],
        chaos: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ProviderType.PYTHINKER:
            return pythinker()
        if self is ProviderType.OPENAI_LEGACY:
            return openai_legacy()
        if self is ProviderType.OPENAI_RESPONSES:
            return openai_responses()
        if self is ProviderType.ANTHROPIC:
            return anthropic()
        if self is ProviderType.GOOGLE_GENAI:
            return google_genai()
        if self is ProviderType.GEMINI:
            return gemini()
        if self is ProviderType.VERTEXAI:
            return vertexai()
        if self is ProviderType.ECHO:
            return echo()
        if self is ProviderType.SCRIPTED_ECHO:
            return scripted_echo()
        if self is ProviderType.CHAOS:
            return chaos()
