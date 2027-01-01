

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSourceCommunity(enum.StrEnum):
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
        if self is PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSourceCommunity.NODE:
            return node()
        if self is PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSourceCommunity.SUBGRAPH:
            return subgraph()
        if self is PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSourceCommunity.TOPOLOGY:
            return topology()
        if self is PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSourceCommunity.DEFAULT:
            return default()
