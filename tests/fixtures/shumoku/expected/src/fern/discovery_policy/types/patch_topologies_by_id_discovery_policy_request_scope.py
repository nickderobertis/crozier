

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PatchTopologiesByIdDiscoveryPolicyRequestScope(enum.StrEnum):
    TOPOLOGY = "topology"
    NODE = "node"

    def visit(self, topology: typing.Callable[[], T_Result], node: typing.Callable[[], T_Result]) -> T_Result:
        if self is PatchTopologiesByIdDiscoveryPolicyRequestScope.TOPOLOGY:
            return topology()
        if self is PatchTopologiesByIdDiscoveryPolicyRequestScope.NODE:
            return node()
