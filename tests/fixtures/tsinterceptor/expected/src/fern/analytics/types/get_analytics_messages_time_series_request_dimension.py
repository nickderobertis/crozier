

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetAnalyticsMessagesTimeSeriesRequestDimension(enum.StrEnum):
    PAYLOAD_METHOD = "payloadMethod"
    PAYLOAD_TOOL_NAME = "payloadToolName"
    USER_ID = "userId"
    SOURCE = "source"
    PAYLOAD_SOURCE = "payloadSource"
    METHOD = "method"
    TOOL_NAME = "toolName"
    SERVER_NAME = "serverName"

    def visit(
        self,
        payload_method: typing.Callable[[], T_Result],
        payload_tool_name: typing.Callable[[], T_Result],
        user_id: typing.Callable[[], T_Result],
        source: typing.Callable[[], T_Result],
        payload_source: typing.Callable[[], T_Result],
        method: typing.Callable[[], T_Result],
        tool_name: typing.Callable[[], T_Result],
        server_name: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetAnalyticsMessagesTimeSeriesRequestDimension.PAYLOAD_METHOD:
            return payload_method()
        if self is GetAnalyticsMessagesTimeSeriesRequestDimension.PAYLOAD_TOOL_NAME:
            return payload_tool_name()
        if self is GetAnalyticsMessagesTimeSeriesRequestDimension.USER_ID:
            return user_id()
        if self is GetAnalyticsMessagesTimeSeriesRequestDimension.SOURCE:
            return source()
        if self is GetAnalyticsMessagesTimeSeriesRequestDimension.PAYLOAD_SOURCE:
            return payload_source()
        if self is GetAnalyticsMessagesTimeSeriesRequestDimension.METHOD:
            return method()
        if self is GetAnalyticsMessagesTimeSeriesRequestDimension.TOOL_NAME:
            return tool_name()
        if self is GetAnalyticsMessagesTimeSeriesRequestDimension.SERVER_NAME:
            return server_name()
