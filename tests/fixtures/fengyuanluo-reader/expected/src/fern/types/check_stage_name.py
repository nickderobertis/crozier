

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CheckStageName(enum.StrEnum):
    SEARCH = "search"
    DISCOVERY = "discovery"
    INFO = "info"
    TOC = "toc"
    CONTENT = "content"

    def visit(
        self,
        search: typing.Callable[[], T_Result],
        discovery: typing.Callable[[], T_Result],
        info: typing.Callable[[], T_Result],
        toc: typing.Callable[[], T_Result],
        content: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CheckStageName.SEARCH:
            return search()
        if self is CheckStageName.DISCOVERY:
            return discovery()
        if self is CheckStageName.INFO:
            return info()
        if self is CheckStageName.TOC:
            return toc()
        if self is CheckStageName.CONTENT:
            return content()
