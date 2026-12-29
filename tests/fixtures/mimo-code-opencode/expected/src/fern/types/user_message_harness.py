

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UserMessageHarness(enum.StrEnum):
    AUTO = "auto"
    CODEX = "codex"
    DEFAULT = "default"

    def visit(
        self,
        auto: typing.Callable[[], T_Result],
        codex: typing.Callable[[], T_Result],
        default: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UserMessageHarness.AUTO:
            return auto()
        if self is UserMessageHarness.CODEX:
            return codex()
        if self is UserMessageHarness.DEFAULT:
            return default()
