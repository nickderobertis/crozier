

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DiscoveryPolicyRuntimeDefaultMode(enum.StrEnum):
    AUTO = "auto"
    OBSERVE = "observe"
    DISABLED = "disabled"

    def visit(
        self,
        auto: typing.Callable[[], T_Result],
        observe: typing.Callable[[], T_Result],
        disabled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DiscoveryPolicyRuntimeDefaultMode.AUTO:
            return auto()
        if self is DiscoveryPolicyRuntimeDefaultMode.OBSERVE:
            return observe()
        if self is DiscoveryPolicyRuntimeDefaultMode.DISABLED:
            return disabled()
