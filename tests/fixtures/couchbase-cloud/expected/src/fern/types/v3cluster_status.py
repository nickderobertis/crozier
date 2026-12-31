

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class V3ClusterStatus(enum.StrEnum):
    DRAFT = "draft"
    DEPLOYING = "deploying"
    DESTROYING = "destroying"
    HEALTHY = "healthy"
    DEGRADED = "degraded"

    def visit(
        self,
        draft: typing.Callable[[], T_Result],
        deploying: typing.Callable[[], T_Result],
        destroying: typing.Callable[[], T_Result],
        healthy: typing.Callable[[], T_Result],
        degraded: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is V3ClusterStatus.DRAFT:
            return draft()
        if self is V3ClusterStatus.DEPLOYING:
            return deploying()
        if self is V3ClusterStatus.DESTROYING:
            return destroying()
        if self is V3ClusterStatus.HEALTHY:
            return healthy()
        if self is V3ClusterStatus.DEGRADED:
            return degraded()
