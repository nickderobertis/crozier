

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DebugMode(enum.StrEnum):
    KEYWORD = "keyword"
    INFO_URL = "info_url"
    TOC_URL = "toc_url"
    CONTENT_URL = "content_url"
    DISCOVERY_URL = "discovery_url"

    def visit(
        self,
        keyword: typing.Callable[[], T_Result],
        info_url: typing.Callable[[], T_Result],
        toc_url: typing.Callable[[], T_Result],
        content_url: typing.Callable[[], T_Result],
        discovery_url: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DebugMode.KEYWORD:
            return keyword()
        if self is DebugMode.INFO_URL:
            return info_url()
        if self is DebugMode.TOC_URL:
            return toc_url()
        if self is DebugMode.CONTENT_URL:
            return content_url()
        if self is DebugMode.DISCOVERY_URL:
            return discovery_url()
