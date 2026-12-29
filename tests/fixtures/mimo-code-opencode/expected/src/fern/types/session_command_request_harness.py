

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SessionCommandRequestHarness(enum.StrEnum):
    """
    Harness mode selected by the session's first user command. Later values are ignored. Auto preserves model/process inference and explicit default forces the native tool schema for non-GPT models. MIMOCODE_CODEX_MODE=false forces the default harness for every model, including GPT.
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
        if self is SessionCommandRequestHarness.AUTO:
            return auto()
        if self is SessionCommandRequestHarness.CODEX:
            return codex()
        if self is SessionCommandRequestHarness.DEFAULT:
            return default()
