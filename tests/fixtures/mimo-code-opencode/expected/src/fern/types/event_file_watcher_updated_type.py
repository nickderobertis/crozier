

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventFileWatcherUpdatedType(enum.StrEnum):
    FILE_WATCHER_UPDATED = "file.watcher.updated"

    def visit(self, file_watcher_updated: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventFileWatcherUpdatedType.FILE_WATCHER_UPDATED:
            return file_watcher_updated()
