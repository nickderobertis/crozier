

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DiscoveryPolicyConfigsValueItemPolicyMode(enum.StrEnum):
    AUTO = "auto"
    OBSERVE = "observe"
    DISABLED = "disabled"

    def visit(
        self,
        auto: typing.Callable[[], T_Result],
        observe: typing.Callable[[], T_Result],
        disabled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DiscoveryPolicyConfigsValueItemPolicyMode.AUTO:
            return auto()
        if self is DiscoveryPolicyConfigsValueItemPolicyMode.OBSERVE:
            return observe()
        if self is DiscoveryPolicyConfigsValueItemPolicyMode.DISABLED:
            return disabled()
