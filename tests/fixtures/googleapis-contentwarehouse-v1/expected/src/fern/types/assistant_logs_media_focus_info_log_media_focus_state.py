

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantLogsMediaFocusInfoLogMediaFocusState(enum.StrEnum):
    """
    The media focus state at the time of the request.
    """

    NO_FOCUS = "NO_FOCUS"
    RECENT_FOCUS = "RECENT_FOCUS"
    STALE_FOCUS = "STALE_FOCUS"
    HARD_FOCUS = "HARD_FOCUS"
    SOFT_FOCUS = "SOFT_FOCUS"

    def visit(
        self,
        no_focus: typing.Callable[[], T_Result],
        recent_focus: typing.Callable[[], T_Result],
        stale_focus: typing.Callable[[], T_Result],
        hard_focus: typing.Callable[[], T_Result],
        soft_focus: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantLogsMediaFocusInfoLogMediaFocusState.NO_FOCUS:
            return no_focus()
        if self is AssistantLogsMediaFocusInfoLogMediaFocusState.RECENT_FOCUS:
            return recent_focus()
        if self is AssistantLogsMediaFocusInfoLogMediaFocusState.STALE_FOCUS:
            return stale_focus()
        if self is AssistantLogsMediaFocusInfoLogMediaFocusState.HARD_FOCUS:
            return hard_focus()
        if self is AssistantLogsMediaFocusInfoLogMediaFocusState.SOFT_FOCUS:
            return soft_focus()
