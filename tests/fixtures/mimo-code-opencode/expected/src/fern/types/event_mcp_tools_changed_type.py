

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventMcpToolsChangedType(enum.StrEnum):
    MCP_TOOLS_CHANGED = "mcp.tools.changed"

    def visit(self, mcp_tools_changed: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventMcpToolsChangedType.MCP_TOOLS_CHANGED:
            return mcp_tools_changed()
