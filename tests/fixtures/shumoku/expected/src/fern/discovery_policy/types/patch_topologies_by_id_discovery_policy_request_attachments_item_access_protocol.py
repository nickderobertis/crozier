

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItemAccessProtocol(enum.StrEnum):
    SNMP = "snmp"

    def visit(self, snmp: typing.Callable[[], T_Result]) -> T_Result:
        if self is PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItemAccessProtocol.SNMP:
            return snmp()
