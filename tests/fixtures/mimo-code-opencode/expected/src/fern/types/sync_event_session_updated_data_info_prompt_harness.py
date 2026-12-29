

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SyncEventSessionUpdatedDataInfoPromptHarness(enum.StrEnum):
    AUTO = "auto"
    CODEX = "codex"
    DEFAULT = "default"

    def visit(
        self,
        auto: typing.Callable[[], T_Result],
        codex: typing.Callable[[], T_Result],
        default: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SyncEventSessionUpdatedDataInfoPromptHarness.AUTO:
            return auto()
        if self is SyncEventSessionUpdatedDataInfoPromptHarness.CODEX:
            return codex()
        if self is SyncEventSessionUpdatedDataInfoPromptHarness.DEFAULT:
            return default()
