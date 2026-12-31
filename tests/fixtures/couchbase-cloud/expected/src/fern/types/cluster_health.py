

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ClusterHealth(enum.StrEnum):
    """
    * `healthy` - denotes that the resource is in a healthy state.
    * `unhealthy` - denotes that the resource is in an uhealthy state.
    * `degraded` - is reported for the overall health of a cluster or overall health for all nodes if all unhealthy nodes in the cluster are failed over.
    * `failedOver` - enotes that a couchbase server node failed over to a new pod. This status is attached only to a node.
    * `inactiveFailed` - is the value of the cluster membership as reported for a couchbase server node when it is in failed over state.
    * `N/A` - is the value of the cluster membership if we are unable to determine the health of the cluster
    """

    HEALTHY = "healthy"
    UNHEALTHY = "unhealthy"
    DEGRADED = "degraded"
    FAILED_OVER = "failedOver"
    INACTIVE_FAILED = "inactiveFailed"
    NOT_APPLICABLE = "N/A"

    def visit(
        self,
        healthy: typing.Callable[[], T_Result],
        unhealthy: typing.Callable[[], T_Result],
        degraded: typing.Callable[[], T_Result],
        failed_over: typing.Callable[[], T_Result],
        inactive_failed: typing.Callable[[], T_Result],
        not_applicable: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ClusterHealth.HEALTHY:
            return healthy()
        if self is ClusterHealth.UNHEALTHY:
            return unhealthy()
        if self is ClusterHealth.DEGRADED:
            return degraded()
        if self is ClusterHealth.FAILED_OVER:
            return failed_over()
        if self is ClusterHealth.INACTIVE_FAILED:
            return inactive_failed()
        if self is ClusterHealth.NOT_APPLICABLE:
            return not_applicable()
