

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GlobalImportRunRequestSourcesItem(enum.StrEnum):
    CC = "cc"
    CODEX = "codex"
    OPENCODE = "opencode"

    def visit(
        self,
        cc: typing.Callable[[], T_Result],
        codex: typing.Callable[[], T_Result],
        opencode: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GlobalImportRunRequestSourcesItem.CC:
            return cc()
        if self is GlobalImportRunRequestSourcesItem.CODEX:
            return codex()
        if self is GlobalImportRunRequestSourcesItem.OPENCODE:
            return opencode()
