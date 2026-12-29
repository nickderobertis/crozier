

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class BrainSourceCreateRequestKind(enum.StrEnum):
    FILE = "file"
    URL = "url"

    def visit(self, file: typing.Callable[[], T_Result], url: typing.Callable[[], T_Result]) -> T_Result:
        if self is BrainSourceCreateRequestKind.FILE:
            return file()
        if self is BrainSourceCreateRequestKind.URL:
            return url()
