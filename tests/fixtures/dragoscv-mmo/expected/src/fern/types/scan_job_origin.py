

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ScanJobOrigin(enum.StrEnum):
    MANUAL = "manual"
    WATCHER = "watcher"

    def visit(self, manual: typing.Callable[[], T_Result], watcher: typing.Callable[[], T_Result]) -> T_Result:
        if self is ScanJobOrigin.MANUAL:
            return manual()
        if self is ScanJobOrigin.WATCHER:
            return watcher()
