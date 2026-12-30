

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSystemNotificationRestrictionsNotificationCategoryStateDisabledReason(enum.StrEnum):
    NONE = "NONE"
    ASSISTANT_CATEGORY_SETTING = "ASSISTANT_CATEGORY_SETTING"
    ASSISTANT_OVERALL_SETTING = "ASSISTANT_OVERALL_SETTING"
    OS_APP_DISABLED = "OS_APP_DISABLED"
    OS_CHANNEL_GROUP_DISABLED = "OS_CHANNEL_GROUP_DISABLED"
    OS_CHANNEL_DISABLED = "OS_CHANNEL_DISABLED"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        assistant_category_setting: typing.Callable[[], T_Result],
        assistant_overall_setting: typing.Callable[[], T_Result],
        os_app_disabled: typing.Callable[[], T_Result],
        os_channel_group_disabled: typing.Callable[[], T_Result],
        os_channel_disabled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSystemNotificationRestrictionsNotificationCategoryStateDisabledReason.NONE:
            return none()
        if (
            self
            is AssistantApiSystemNotificationRestrictionsNotificationCategoryStateDisabledReason.ASSISTANT_CATEGORY_SETTING
        ):
            return assistant_category_setting()
        if (
            self
            is AssistantApiSystemNotificationRestrictionsNotificationCategoryStateDisabledReason.ASSISTANT_OVERALL_SETTING
        ):
            return assistant_overall_setting()
        if self is AssistantApiSystemNotificationRestrictionsNotificationCategoryStateDisabledReason.OS_APP_DISABLED:
            return os_app_disabled()
        if (
            self
            is AssistantApiSystemNotificationRestrictionsNotificationCategoryStateDisabledReason.OS_CHANNEL_GROUP_DISABLED
        ):
            return os_channel_group_disabled()
        if (
            self
            is AssistantApiSystemNotificationRestrictionsNotificationCategoryStateDisabledReason.OS_CHANNEL_DISABLED
        ):
            return os_channel_disabled()
