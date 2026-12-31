

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DiscoveryPolicyNodesValueSourceCommunity(enum.StrEnum):
    NODE = "node"
    SUBGRAPH = "subgraph"
    TOPOLOGY = "topology"
    DEFAULT = "default"

    def visit(
        self,
        node: typing.Callable[[], T_Result],
        subgraph: typing.Callable[[], T_Result],
        topology: typing.Callable[[], T_Result],
        default: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DiscoveryPolicyNodesValueSourceCommunity.NODE:
            return node()
        if self is DiscoveryPolicyNodesValueSourceCommunity.SUBGRAPH:
            return subgraph()
        if self is DiscoveryPolicyNodesValueSourceCommunity.TOPOLOGY:
            return topology()
        if self is DiscoveryPolicyNodesValueSourceCommunity.DEFAULT:
            return default()
