

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetClustersHealthResponseDataClustersItemStatus(enum.StrEnum):
    HEALTHY = "healthy"
    FAIR = "fair"
    POOR = "poor"
    CRITICAL = "critical"

    def visit(
        self,
        healthy: typing.Callable[[], T_Result],
        fair: typing.Callable[[], T_Result],
        poor: typing.Callable[[], T_Result],
        critical: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetClustersHealthResponseDataClustersItemStatus.HEALTHY:
            return healthy()
        if self is GetClustersHealthResponseDataClustersItemStatus.FAIR:
            return fair()
        if self is GetClustersHealthResponseDataClustersItemStatus.POOR:
            return poor()
        if self is GetClustersHealthResponseDataClustersItemStatus.CRITICAL:
            return critical()
