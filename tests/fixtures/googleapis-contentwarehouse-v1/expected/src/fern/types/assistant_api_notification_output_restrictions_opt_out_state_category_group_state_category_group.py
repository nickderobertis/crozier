

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiNotificationOutputRestrictionsOptOutStateCategoryGroupStateCategoryGroup(enum.StrEnum):
    UNSPECIFIED = "UNSPECIFIED"
    SYSTEM = "SYSTEM"
    PROMOTIONAL = "PROMOTIONAL"
    SUBSCRIPTIONS = "SUBSCRIPTIONS"
    PROACTIVE = "PROACTIVE"
    REMINDERS = "REMINDERS"
    EXTENDED_ANSWERS = "EXTENDED_ANSWERS"
    FEEDBACK = "FEEDBACK"
    ACTIONS_ON_GOOGLE = "ACTIONS_ON_GOOGLE"
    DUO_MISSED_CALLS = "DUO_MISSED_CALLS"
    HOME_AUTOMATION = "HOME_AUTOMATION"
    GETTING_AROUND = "GETTING_AROUND"
    UNIT_TESTING = "UNIT_TESTING"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        system: typing.Callable[[], T_Result],
        promotional: typing.Callable[[], T_Result],
        subscriptions: typing.Callable[[], T_Result],
        proactive: typing.Callable[[], T_Result],
        reminders: typing.Callable[[], T_Result],
        extended_answers: typing.Callable[[], T_Result],
        feedback: typing.Callable[[], T_Result],
        actions_on_google: typing.Callable[[], T_Result],
        duo_missed_calls: typing.Callable[[], T_Result],
        home_automation: typing.Callable[[], T_Result],
        getting_around: typing.Callable[[], T_Result],
        unit_testing: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryGroupStateCategoryGroup.UNSPECIFIED:
            return unspecified()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryGroupStateCategoryGroup.SYSTEM:
            return system()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryGroupStateCategoryGroup.PROMOTIONAL:
            return promotional()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryGroupStateCategoryGroup.SUBSCRIPTIONS:
            return subscriptions()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryGroupStateCategoryGroup.PROACTIVE:
            return proactive()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryGroupStateCategoryGroup.REMINDERS:
            return reminders()
        if (
            self
            is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryGroupStateCategoryGroup.EXTENDED_ANSWERS
        ):
            return extended_answers()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryGroupStateCategoryGroup.FEEDBACK:
            return feedback()
        if (
            self
            is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryGroupStateCategoryGroup.ACTIONS_ON_GOOGLE
        ):
            return actions_on_google()
        if (
            self
            is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryGroupStateCategoryGroup.DUO_MISSED_CALLS
        ):
            return duo_missed_calls()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryGroupStateCategoryGroup.HOME_AUTOMATION:
            return home_automation()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryGroupStateCategoryGroup.GETTING_AROUND:
            return getting_around()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryGroupStateCategoryGroup.UNIT_TESTING:
            return unit_testing()
