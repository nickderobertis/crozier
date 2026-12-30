

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialGraphApiProtoPromptActiveState(enum.StrEnum):
    """
    Indicates if this prompt is active regardless of its reccurrence date, dismiss date or notification triggers. This is required.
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
        if self is SocialGraphApiProtoPromptActiveState.UNKNOWN_ACTIVE_STATE:
            return unknown_active_state()
        if self is SocialGraphApiProtoPromptActiveState.ACTIVE:
            return active()
        if self is SocialGraphApiProtoPromptActiveState.DISABLED:
            return disabled()
