

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DiscoveryPolicySubgraphsValueItemPolicyMode(enum.StrEnum):
    AUTO = "auto"
    OBSERVE = "observe"
    DISABLED = "disabled"

    def visit(
        self,
        auto: typing.Callable[[], T_Result],
        observe: typing.Callable[[], T_Result],
        disabled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DiscoveryPolicySubgraphsValueItemPolicyMode.AUTO:
            return auto()
        if self is DiscoveryPolicySubgraphsValueItemPolicyMode.OBSERVE:
            return observe()
        if self is DiscoveryPolicySubgraphsValueItemPolicyMode.DISABLED:
            return disabled()
