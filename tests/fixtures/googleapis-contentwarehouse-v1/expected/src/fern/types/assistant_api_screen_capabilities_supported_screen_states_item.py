

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiScreenCapabilitiesSupportedScreenStatesItem(enum.StrEnum):
    UNKNOWN_SCREEN_STATE = "UNKNOWN_SCREEN_STATE"
    ON = "ON"
    OFF = "OFF"

    def visit(
        self,
        unknown_screen_state: typing.Callable[[], T_Result],
        on: typing.Callable[[], T_Result],
        off: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiScreenCapabilitiesSupportedScreenStatesItem.UNKNOWN_SCREEN_STATE:
            return unknown_screen_state()
        if self is AssistantApiScreenCapabilitiesSupportedScreenStatesItem.ON:
            return on()
        if self is AssistantApiScreenCapabilitiesSupportedScreenStatesItem.OFF:
            return off()
