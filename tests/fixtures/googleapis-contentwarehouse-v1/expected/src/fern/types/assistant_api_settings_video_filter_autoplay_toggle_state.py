

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSettingsVideoFilterAutoplayToggleState(enum.StrEnum):
    """
    State that indicates whether autoplay is enabled for youtube videos.
    """

    UNKNOWN_STATE = "UNKNOWN_STATE"
    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    def visit(
        self,
        unknown_state: typing.Callable[[], T_Result],
        enabled: typing.Callable[[], T_Result],
        disabled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSettingsVideoFilterAutoplayToggleState.UNKNOWN_STATE:
            return unknown_state()
        if self is AssistantApiSettingsVideoFilterAutoplayToggleState.ENABLED:
            return enabled()
        if self is AssistantApiSettingsVideoFilterAutoplayToggleState.DISABLED:
            return disabled()
