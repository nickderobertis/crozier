

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiDeviceCapabilitiesNotificationCapabilities(enum.StrEnum):
    """
    DEPRECATED: Use SystemNotificationRestrictions instead. Specifies whether the surface is able to display notifications. This field is superficially similar to ProactiveNotificationOutput, but unlike that field which tracks a per-user preference on the OPA side, this field captures whether the surface is capable of displaying notifications.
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
        if self is AssistantApiDeviceCapabilitiesNotificationCapabilities.NO_NOTIFICATION_CAPABILITY:
            return no_notification_capability()
        if self is AssistantApiDeviceCapabilitiesNotificationCapabilities.NOTIFICATIONS_DISABLED:
            return notifications_disabled()
        if self is AssistantApiDeviceCapabilitiesNotificationCapabilities.NOTIFICATIONS_ENABLED:
            return notifications_enabled()
