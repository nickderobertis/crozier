

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventMetricsTryBestDetectedPropertiesReason(enum.StrEnum):
    EDIT_REPEAT = "edit_repeat"
    BASH_RETRY = "bash_retry"
    ACTION_STREAK = "action_streak"

    def visit(
        self,
        edit_repeat: typing.Callable[[], T_Result],
        bash_retry: typing.Callable[[], T_Result],
        action_streak: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EventMetricsTryBestDetectedPropertiesReason.EDIT_REPEAT:
            return edit_repeat()
        if self is EventMetricsTryBestDetectedPropertiesReason.BASH_RETRY:
            return bash_retry()
        if self is EventMetricsTryBestDetectedPropertiesReason.ACTION_STREAK:
            return action_streak()
