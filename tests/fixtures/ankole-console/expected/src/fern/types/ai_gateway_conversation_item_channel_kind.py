

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AiGatewayConversationItemChannelKind(enum.StrEnum):
    IM_DM = "im_dm"
    IM_GROUP = "im_group"
    WEBHOOK_ENDPOINT = "webhook_endpoint"
    ISSUE = "issue"
    ALERT_STREAM = "alert_stream"
    UNKNOWN = "unknown"

    def visit(
        self,
        im_dm: typing.Callable[[], T_Result],
        im_group: typing.Callable[[], T_Result],
        webhook_endpoint: typing.Callable[[], T_Result],
        issue: typing.Callable[[], T_Result],
        alert_stream: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AiGatewayConversationItemChannelKind.IM_DM:
            return im_dm()
        if self is AiGatewayConversationItemChannelKind.IM_GROUP:
            return im_group()
        if self is AiGatewayConversationItemChannelKind.WEBHOOK_ENDPOINT:
            return webhook_endpoint()
        if self is AiGatewayConversationItemChannelKind.ISSUE:
            return issue()
        if self is AiGatewayConversationItemChannelKind.ALERT_STREAM:
            return alert_stream()
        if self is AiGatewayConversationItemChannelKind.UNKNOWN:
            return unknown()
