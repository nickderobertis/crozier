

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class McpSamplingPolicy(enum.StrEnum):
    """
    Policy for MCP client-side sampling (`sampling/createMessage`) from this server: deny, ask (default), or allow.
    """

    DENY = "deny"
    ASK = "ask"
    ALLOW = "allow"

    def visit(
        self,
        deny: typing.Callable[[], T_Result],
        ask: typing.Callable[[], T_Result],
        allow: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is McpSamplingPolicy.DENY:
            return deny()
        if self is McpSamplingPolicy.ASK:
            return ask()
        if self is McpSamplingPolicy.ALLOW:
            return allow()
