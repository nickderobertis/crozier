

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetServiceConfigurationRequestServiceName(enum.StrEnum):
    GRATUITOUS_ARP = "gratuitous-arp"

    def visit(self, gratuitous_arp: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetServiceConfigurationRequestServiceName.GRATUITOUS_ARP:
            return gratuitous_arp()
