

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AlertTimeSeriesQueryDimension(enum.StrEnum):
    """
    The dimension to group by
    """

    POLICY_ID = "policyId"
    FILTER_NAME = "filterName"
    SEEN = "seen"
    SEVERITY = "severity"
    SERVER_ID = "serverId"
    CLIENT_ID = "clientId"
    CLIENT_TYPE = "clientType"

    def visit(
        self,
        policy_id: typing.Callable[[], T_Result],
        filter_name: typing.Callable[[], T_Result],
        seen: typing.Callable[[], T_Result],
        severity: typing.Callable[[], T_Result],
        server_id: typing.Callable[[], T_Result],
        client_id: typing.Callable[[], T_Result],
        client_type: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AlertTimeSeriesQueryDimension.POLICY_ID:
            return policy_id()
        if self is AlertTimeSeriesQueryDimension.FILTER_NAME:
            return filter_name()
        if self is AlertTimeSeriesQueryDimension.SEEN:
            return seen()
        if self is AlertTimeSeriesQueryDimension.SEVERITY:
            return severity()
        if self is AlertTimeSeriesQueryDimension.SERVER_ID:
            return server_id()
        if self is AlertTimeSeriesQueryDimension.CLIENT_ID:
            return client_id()
        if self is AlertTimeSeriesQueryDimension.CLIENT_TYPE:
            return client_type()
