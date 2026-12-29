

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FileContentType(enum.StrEnum):
    TEXT = "text"
    BINARY = "binary"

    def visit(self, text: typing.Callable[[], T_Result], binary: typing.Callable[[], T_Result]) -> T_Result:
        if self is FileContentType.TEXT:
            return text()
        if self is FileContentType.BINARY:
            return binary()
