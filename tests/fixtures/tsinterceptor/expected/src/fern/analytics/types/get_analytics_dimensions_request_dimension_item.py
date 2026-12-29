

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetAnalyticsDimensionsRequestDimensionItem(enum.StrEnum):
    USER_ID = "userId"
    SOURCE = "source"
    PAYLOAD_SOURCE = "payloadSource"
    PAYLOAD_METHOD = "payloadMethod"
    PAYLOAD_TOOL_NAME = "payloadToolName"
    POLICY_ID = "policyId"
    CONDITION_NAME = "conditionName"
    SEEN = "seen"
    SEVERITY = "severity"

    def visit(
        self,
        user_id: typing.Callable[[], T_Result],
        source: typing.Callable[[], T_Result],
        payload_source: typing.Callable[[], T_Result],
        payload_method: typing.Callable[[], T_Result],
        payload_tool_name: typing.Callable[[], T_Result],
        policy_id: typing.Callable[[], T_Result],
        condition_name: typing.Callable[[], T_Result],
        seen: typing.Callable[[], T_Result],
        severity: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetAnalyticsDimensionsRequestDimensionItem.USER_ID:
            return user_id()
        if self is GetAnalyticsDimensionsRequestDimensionItem.SOURCE:
            return source()
        if self is GetAnalyticsDimensionsRequestDimensionItem.PAYLOAD_SOURCE:
            return payload_source()
        if self is GetAnalyticsDimensionsRequestDimensionItem.PAYLOAD_METHOD:
            return payload_method()
        if self is GetAnalyticsDimensionsRequestDimensionItem.PAYLOAD_TOOL_NAME:
            return payload_tool_name()
        if self is GetAnalyticsDimensionsRequestDimensionItem.POLICY_ID:
            return policy_id()
        if self is GetAnalyticsDimensionsRequestDimensionItem.CONDITION_NAME:
            return condition_name()
        if self is GetAnalyticsDimensionsRequestDimensionItem.SEEN:
            return seen()
        if self is GetAnalyticsDimensionsRequestDimensionItem.SEVERITY:
            return severity()
