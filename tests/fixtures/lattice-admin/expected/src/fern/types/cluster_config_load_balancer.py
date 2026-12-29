

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ClusterConfigLoadBalancer(enum.StrEnum):
    """
    Load balancing algorithm
    """

    ROUND_ROBIN = "round_robin"
    LEAST_REQUEST = "least_request"
    RANDOM = "random"
    RING_HASH = "ring_hash"
    MAGLEV = "maglev"

    def visit(
        self,
        round_robin: typing.Callable[[], T_Result],
        least_request: typing.Callable[[], T_Result],
        random: typing.Callable[[], T_Result],
        ring_hash: typing.Callable[[], T_Result],
        maglev: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ClusterConfigLoadBalancer.ROUND_ROBIN:
            return round_robin()
        if self is ClusterConfigLoadBalancer.LEAST_REQUEST:
            return least_request()
        if self is ClusterConfigLoadBalancer.RANDOM:
            return random()
        if self is ClusterConfigLoadBalancer.RING_HASH:
            return ring_hash()
        if self is ClusterConfigLoadBalancer.MAGLEV:
            return maglev()
