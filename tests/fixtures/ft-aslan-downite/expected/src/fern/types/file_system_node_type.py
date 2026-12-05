

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FileSystemNodeType(enum.StrEnum):
    DIR = "dir"
    FILE = "file"
    PARENT = "parent"

    def visit(
        self,
        dir: typing.Callable[[], T_Result],
        file: typing.Callable[[], T_Result],
        parent: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FileSystemNodeType.DIR:
            return dir()
        if self is FileSystemNodeType.FILE:
            return file()
        if self is FileSystemNodeType.PARENT:
            return parent()
