

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiDeviceCapabilitiesPopOnLockscreenCapability(enum.StrEnum):
    """
    Capability to support Pop on lockscreen.
    """

    POP_ON_LOCKSCREEN_DEFAULT = "POP_ON_LOCKSCREEN_DEFAULT"
    POP_ON_LOCKSCREEN_ENABLED = "POP_ON_LOCKSCREEN_ENABLED"
    POP_ON_LOCKSCREEN_DISABLED = "POP_ON_LOCKSCREEN_DISABLED"

    def visit(
        self,
        pop_on_lockscreen_default: typing.Callable[[], T_Result],
        pop_on_lockscreen_enabled: typing.Callable[[], T_Result],
        pop_on_lockscreen_disabled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiDeviceCapabilitiesPopOnLockscreenCapability.POP_ON_LOCKSCREEN_DEFAULT:
            return pop_on_lockscreen_default()
        if self is AssistantApiDeviceCapabilitiesPopOnLockscreenCapability.POP_ON_LOCKSCREEN_ENABLED:
            return pop_on_lockscreen_enabled()
        if self is AssistantApiDeviceCapabilitiesPopOnLockscreenCapability.POP_ON_LOCKSCREEN_DISABLED:
            return pop_on_lockscreen_disabled()
