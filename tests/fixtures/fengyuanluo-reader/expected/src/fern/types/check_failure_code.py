

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CheckFailureCode(enum.StrEnum):
    TIMEOUT = "timeout"
    JS_FAILED = "js_failed"
    WEBSITE_FAILED = "website_failed"
    SEARCH_FAILED = "search_failed"
    DISCOVERY_FAILED = "discovery_failed"
    INFO_FAILED = "info_failed"
    TOC_FAILED = "toc_failed"
    CONTENT_FAILED = "content_failed"

    def visit(
        self,
        timeout: typing.Callable[[], T_Result],
        js_failed: typing.Callable[[], T_Result],
        website_failed: typing.Callable[[], T_Result],
        search_failed: typing.Callable[[], T_Result],
        discovery_failed: typing.Callable[[], T_Result],
        info_failed: typing.Callable[[], T_Result],
        toc_failed: typing.Callable[[], T_Result],
        content_failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CheckFailureCode.TIMEOUT:
            return timeout()
        if self is CheckFailureCode.JS_FAILED:
            return js_failed()
        if self is CheckFailureCode.WEBSITE_FAILED:
            return website_failed()
        if self is CheckFailureCode.SEARCH_FAILED:
            return search_failed()
        if self is CheckFailureCode.DISCOVERY_FAILED:
            return discovery_failed()
        if self is CheckFailureCode.INFO_FAILED:
            return info_failed()
        if self is CheckFailureCode.TOC_FAILED:
            return toc_failed()
        if self is CheckFailureCode.CONTENT_FAILED:
            return content_failed()
