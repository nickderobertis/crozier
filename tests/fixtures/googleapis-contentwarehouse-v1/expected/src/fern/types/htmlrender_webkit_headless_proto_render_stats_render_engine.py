

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HtmlrenderWebkitHeadlessProtoRenderStatsRenderEngine(enum.StrEnum):
    """
    Render engine used to render this document.
    """

    UNKNOWN = "UNKNOWN"
    BLINK_HEADLESS = "BLINK_HEADLESS"
    CHROME_HEADLESS = "CHROME_HEADLESS"
    UNKNOWN_DUE_TO_RPC_FAILURE = "UNKNOWN_DUE_TO_RPC_FAILURE"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        blink_headless: typing.Callable[[], T_Result],
        chrome_headless: typing.Callable[[], T_Result],
        unknown_due_to_rpc_failure: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HtmlrenderWebkitHeadlessProtoRenderStatsRenderEngine.UNKNOWN:
            return unknown()
        if self is HtmlrenderWebkitHeadlessProtoRenderStatsRenderEngine.BLINK_HEADLESS:
            return blink_headless()
        if self is HtmlrenderWebkitHeadlessProtoRenderStatsRenderEngine.CHROME_HEADLESS:
            return chrome_headless()
        if self is HtmlrenderWebkitHeadlessProtoRenderStatsRenderEngine.UNKNOWN_DUE_TO_RPC_FAILURE:
            return unknown_due_to_rpc_failure()
