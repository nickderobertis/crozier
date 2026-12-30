

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSystemNotificationRestrictionsNotificationCapabilities(enum.StrEnum):
    """
    Specifies whether the surface is able to display notifications.
    """

    NO_NOTIFICATION_CAPABILITY = "NO_NOTIFICATION_CAPABILITY"
    NOTIFICATIONS_DISABLED = "NOTIFICATIONS_DISABLED"
    NOTIFICATIONS_ENABLED = "NOTIFICATIONS_ENABLED"

    def visit(
        self,
        no_notification_capability: typing.Callable[[], T_Result],
        notifications_disabled: typing.Callable[[], T_Result],
        notifications_enabled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSystemNotificationRestrictionsNotificationCapabilities.NO_NOTIFICATION_CAPABILITY:
            return no_notification_capability()
        if self is AssistantApiSystemNotificationRestrictionsNotificationCapabilities.NOTIFICATIONS_DISABLED:
            return notifications_disabled()
        if self is AssistantApiSystemNotificationRestrictionsNotificationCapabilities.NOTIFICATIONS_ENABLED:
            return notifications_enabled()
