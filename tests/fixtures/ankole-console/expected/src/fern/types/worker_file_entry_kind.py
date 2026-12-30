

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WorkerFileEntryKind(enum.StrEnum):
    FILE = "file"
    DIRECTORY = "directory"
    OTHER = "other"

    def visit(
        self,
        file: typing.Callable[[], T_Result],
        directory: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is WorkerFileEntryKind.FILE:
            return file()
        if self is WorkerFileEntryKind.DIRECTORY:
            return directory()
        if self is WorkerFileEntryKind.OTHER:
            return other()
