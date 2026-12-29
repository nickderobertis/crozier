

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SessionPromptAsyncRequestHarness(enum.StrEnum):
    """
    Harness mode selected by the session's first user query. Later values are ignored. Auto preserves model/process inference and explicit default forces the native tool schema for non-GPT models. MIMOCODE_CODEX_MODE=false forces the default harness for every model, including GPT.
    """

    AUTO = "auto"
    CODEX = "codex"
    DEFAULT = "default"

    def visit(
        self,
        auto: typing.Callable[[], T_Result],
        codex: typing.Callable[[], T_Result],
        default: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SessionPromptAsyncRequestHarness.AUTO:
            return auto()
        if self is SessionPromptAsyncRequestHarness.CODEX:
            return codex()
        if self is SessionPromptAsyncRequestHarness.DEFAULT:
            return default()
