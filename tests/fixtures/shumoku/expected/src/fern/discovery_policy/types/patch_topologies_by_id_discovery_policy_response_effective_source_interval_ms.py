

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSourceIntervalMs(enum.StrEnum):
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
        if self is PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSourceIntervalMs.NODE:
            return node()
        if self is PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSourceIntervalMs.SUBGRAPH:
            return subgraph()
        if self is PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSourceIntervalMs.TOPOLOGY:
            return topology()
        if self is PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSourceIntervalMs.DEFAULT:
            return default()
