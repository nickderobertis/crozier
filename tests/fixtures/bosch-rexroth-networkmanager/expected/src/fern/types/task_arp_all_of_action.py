

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TaskArpAllOfAction(enum.StrEnum):
    """
    The arp task
    """

    ARP = "arp"

    def visit(self, arp: typing.Callable[[], T_Result]) -> T_Result:
        if self is TaskArpAllOfAction.ARP:
            return arp()
