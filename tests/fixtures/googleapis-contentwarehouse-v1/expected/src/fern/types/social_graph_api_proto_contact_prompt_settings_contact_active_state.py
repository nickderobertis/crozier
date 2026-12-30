

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialGraphApiProtoContactPromptSettingsContactActiveState(enum.StrEnum):
    """
    Indicates if any reminders are active for entire contact. This will affect both connection reminders and date reminders such as birthday reminders. This is required.
    """

    UNKNOWN_ACTIVE_STATE = "UNKNOWN_ACTIVE_STATE"
    ACTIVE = "ACTIVE"
    DISABLED = "DISABLED"

    def visit(
        self,
        unknown_active_state: typing.Callable[[], T_Result],
        active: typing.Callable[[], T_Result],
        disabled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SocialGraphApiProtoContactPromptSettingsContactActiveState.UNKNOWN_ACTIVE_STATE:
            return unknown_active_state()
        if self is SocialGraphApiProtoContactPromptSettingsContactActiveState.ACTIVE:
            return active()
        if self is SocialGraphApiProtoContactPromptSettingsContactActiveState.DISABLED:
            return disabled()
