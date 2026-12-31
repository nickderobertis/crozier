

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DiscoveryPolicySubgraphsValueItemAccessProtocol(enum.StrEnum):
    SNMP = "snmp"

    def visit(self, snmp: typing.Callable[[], T_Result]) -> T_Result:
        if self is DiscoveryPolicySubgraphsValueItemAccessProtocol.SNMP:
            return snmp()
