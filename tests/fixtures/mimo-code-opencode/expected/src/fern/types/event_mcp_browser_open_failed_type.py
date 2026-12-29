

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventMcpBrowserOpenFailedType(enum.StrEnum):
    MCP_BROWSER_OPEN_FAILED = "mcp.browser.open.failed"

    def visit(self, mcp_browser_open_failed: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventMcpBrowserOpenFailedType.MCP_BROWSER_OPEN_FAILED:
            return mcp_browser_open_failed()
