

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiAppControlSupportEnabled(enum.StrEnum):
    DEFAULT_DISABLED = "DEFAULT_DISABLED"
    ENABLED_WITH_SMART_DICTATION = "ENABLED_WITH_SMART_DICTATION"

    def visit(
        self,
        default_disabled: typing.Callable[[], T_Result],
        enabled_with_smart_dictation: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiAppControlSupportEnabled.DEFAULT_DISABLED:
            return default_disabled()
        if self is AssistantApiAppControlSupportEnabled.ENABLED_WITH_SMART_DICTATION:
            return enabled_with_smart_dictation()
