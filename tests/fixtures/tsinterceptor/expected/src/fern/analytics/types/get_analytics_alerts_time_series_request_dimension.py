

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetAnalyticsAlertsTimeSeriesRequestDimension(enum.StrEnum):
    POLICY_ID = "policyId"
    CONDITION_NAME = "conditionName"
    SEEN = "seen"
    SEVERITY = "severity"
    PAYLOAD_SOURCE = "payloadSource"
    PAYLOAD_TOOL_NAME = "payloadToolName"

    def visit(
        self,
        policy_id: typing.Callable[[], T_Result],
        condition_name: typing.Callable[[], T_Result],
        seen: typing.Callable[[], T_Result],
        severity: typing.Callable[[], T_Result],
        payload_source: typing.Callable[[], T_Result],
        payload_tool_name: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetAnalyticsAlertsTimeSeriesRequestDimension.POLICY_ID:
            return policy_id()
        if self is GetAnalyticsAlertsTimeSeriesRequestDimension.CONDITION_NAME:
            return condition_name()
        if self is GetAnalyticsAlertsTimeSeriesRequestDimension.SEEN:
            return seen()
        if self is GetAnalyticsAlertsTimeSeriesRequestDimension.SEVERITY:
            return severity()
        if self is GetAnalyticsAlertsTimeSeriesRequestDimension.PAYLOAD_SOURCE:
            return payload_source()
        if self is GetAnalyticsAlertsTimeSeriesRequestDimension.PAYLOAD_TOOL_NAME:
            return payload_tool_name()
