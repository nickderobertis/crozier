

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GlobalSessionPromptHarness(enum.StrEnum):
    AUTO = "auto"
    CODEX = "codex"
    DEFAULT = "default"

    def visit(
        self,
        auto: typing.Callable[[], T_Result],
        codex: typing.Callable[[], T_Result],
        default: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GlobalSessionPromptHarness.AUTO:
            return auto()
        if self is GlobalSessionPromptHarness.CODEX:
            return codex()
        if self is GlobalSessionPromptHarness.DEFAULT:
            return default()
