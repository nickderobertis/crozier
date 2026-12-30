

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiOutputRestrictionsProactiveNotificationOutput(enum.StrEnum):
    """
    This controls if the server can proactively send notification to users, and it does not affect scenarios that users ask for information. The notification may include TTS and lights. It could be only lights for chirp.
    """

    UNKNOWN_PROACTIVE_NOTIFICATION = "UNKNOWN_PROACTIVE_NOTIFICATION"
    NO_PROACTIVE_NOTIFICATION = "NO_PROACTIVE_NOTIFICATION"
    ALL_PROACTIVE_NOTIFICATIONS = "ALL_PROACTIVE_NOTIFICATIONS"

    def visit(
        self,
        unknown_proactive_notification: typing.Callable[[], T_Result],
        no_proactive_notification: typing.Callable[[], T_Result],
        all_proactive_notifications: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiOutputRestrictionsProactiveNotificationOutput.UNKNOWN_PROACTIVE_NOTIFICATION:
            return unknown_proactive_notification()
        if self is AssistantApiOutputRestrictionsProactiveNotificationOutput.NO_PROACTIVE_NOTIFICATION:
            return no_proactive_notification()
        if self is AssistantApiOutputRestrictionsProactiveNotificationOutput.ALL_PROACTIVE_NOTIFICATIONS:
            return all_proactive_notifications()
