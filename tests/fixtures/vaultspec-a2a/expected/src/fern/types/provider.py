

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Provider(enum.StrEnum):
    """
    Supported LLM providers.
    """

    ANTIGRAVITY = "antigravity"
    CLAUDE = "claude"
    CODEX = "codex"
    DETERMINISTIC = "deterministic"
    KIMI = "kimi"
    MOCK = "mock"
    OPENAI = "openai"
    ZAI = "zai"
    ZHIPU = "zhipu"

    def visit(
        self,
        antigravity: typing.Callable[[], T_Result],
        claude: typing.Callable[[], T_Result],
        codex: typing.Callable[[], T_Result],
        deterministic: typing.Callable[[], T_Result],
        kimi: typing.Callable[[], T_Result],
        mock: typing.Callable[[], T_Result],
        openai: typing.Callable[[], T_Result],
        zai: typing.Callable[[], T_Result],
        zhipu: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Provider.ANTIGRAVITY:
            return antigravity()
        if self is Provider.CLAUDE:
            return claude()
        if self is Provider.CODEX:
            return codex()
        if self is Provider.DETERMINISTIC:
            return deterministic()
        if self is Provider.KIMI:
            return kimi()
        if self is Provider.MOCK:
            return mock()
        if self is Provider.OPENAI:
            return openai()
        if self is Provider.ZAI:
            return zai()
        if self is Provider.ZHIPU:
            return zhipu()
