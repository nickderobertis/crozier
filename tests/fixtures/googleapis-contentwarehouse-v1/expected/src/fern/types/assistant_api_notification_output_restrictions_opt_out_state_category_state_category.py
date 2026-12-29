

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory(enum.StrEnum):
    UNSPECIFIED = "UNSPECIFIED"
    SYSTEM_REQUIRED_LOW_PRIORITY = "SYSTEM_REQUIRED_LOW_PRIORITY"
    SYSTEM_REQUIRED_HIGH_PRIORITY = "SYSTEM_REQUIRED_HIGH_PRIORITY"
    DISCOVERY = "DISCOVERY"
    REALTIME_PROMOTIONAL = "REALTIME_PROMOTIONAL"
    SUBSCRIPTIONS = "SUBSCRIPTIONS"
    FLIGHT_UPDATES = "FLIGHT_UPDATES"
    TRANSPORT_UPDATES = "TRANSPORT_UPDATES"
    BILL_UPDATES = "BILL_UPDATES"
    PACKAGE_DELIVERY_UPDATES = "PACKAGE_DELIVERY_UPDATES"
    EVENT_UPDATES = "EVENT_UPDATES"
    DUE_DATE_UPDATES = "DUE_DATE_UPDATES"
    CELEBRATION_UPDATES = "CELEBRATION_UPDATES"
    ROUTINE_UPDATES = "ROUTINE_UPDATES"
    TASK_SUGGESTIONS = "TASK_SUGGESTIONS"
    AT_A_PLACE = "AT_A_PLACE"
    APP_RECOMMENDATIONS = "APP_RECOMMENDATIONS"
    TRAVEL_UPDATES = "TRAVEL_UPDATES"
    REMINDER_DUE = "REMINDER_DUE"
    NEW_REMINDER_ASSIGNMENT = "NEW_REMINDER_ASSIGNMENT"
    ASSIGNED_REMINDER_DUE = "ASSIGNED_REMINDER_DUE"
    ROUTINE_SETTINGS_UPDATES = "ROUTINE_SETTINGS_UPDATES"
    MAPS_OR_DIRECTIONS = "MAPS_OR_DIRECTIONS"
    MOVIE_SHOWTIMES = "MOVIE_SHOWTIMES"
    SPORTS_UPDATES = "SPORTS_UPDATES"
    NEWS_UPDATES = "NEWS_UPDATES"
    SONGS_AND_ARTISTS = "SONGS_AND_ARTISTS"
    TRANSLATIONS = "TRANSLATIONS"
    ANSWERS_TO_QUESTIONS = "ANSWERS_TO_QUESTIONS"
    SETTINGS_LINKS = "SETTINGS_LINKS"
    RESERVATION_UPDATES = "RESERVATION_UPDATES"
    DEPRECATED_FEEDBACK_REQUESTS = "DEPRECATED_FEEDBACK_REQUESTS"
    FEEDBACK_REQUESTS = "FEEDBACK_REQUESTS"
    ACTIONS_ON_GOOGLE = "ACTIONS_ON_GOOGLE"
    DUO_MISSED_CALLS = "DUO_MISSED_CALLS"
    HOME_AUTOMATION = "HOME_AUTOMATION"
    TIME_TO_LEAVE = "TIME_TO_LEAVE"
    COMMUTE = "COMMUTE"
    OCCASIONALLY_REPEATED_ACTIONS = "OCCASIONALLY_REPEATED_ACTIONS"
    FREQUENTLY_REPEATED_ACTIONS = "FREQUENTLY_REPEATED_ACTIONS"
    ASPIRE = "ASPIRE"
    ASSISTANT_DRIVING_MODE = "ASSISTANT_DRIVING_MODE"
    DISCOVERY_DEFAULT_PRIORITY = "DISCOVERY_DEFAULT_PRIORITY"
    HOLIDAY_REMINDERS = "HOLIDAY_REMINDERS"
    CROSS_DEVICE_TIMER = "CROSS_DEVICE_TIMER"
    LIVE_CARD = "LIVE_CARD"
    ASYNC_ACTION = "ASYNC_ACTION"
    UNIT_TESTING = "UNIT_TESTING"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        system_required_low_priority: typing.Callable[[], T_Result],
        system_required_high_priority: typing.Callable[[], T_Result],
        discovery: typing.Callable[[], T_Result],
        realtime_promotional: typing.Callable[[], T_Result],
        subscriptions: typing.Callable[[], T_Result],
        flight_updates: typing.Callable[[], T_Result],
        transport_updates: typing.Callable[[], T_Result],
        bill_updates: typing.Callable[[], T_Result],
        package_delivery_updates: typing.Callable[[], T_Result],
        event_updates: typing.Callable[[], T_Result],
        due_date_updates: typing.Callable[[], T_Result],
        celebration_updates: typing.Callable[[], T_Result],
        routine_updates: typing.Callable[[], T_Result],
        task_suggestions: typing.Callable[[], T_Result],
        at_a_place: typing.Callable[[], T_Result],
        app_recommendations: typing.Callable[[], T_Result],
        travel_updates: typing.Callable[[], T_Result],
        reminder_due: typing.Callable[[], T_Result],
        new_reminder_assignment: typing.Callable[[], T_Result],
        assigned_reminder_due: typing.Callable[[], T_Result],
        routine_settings_updates: typing.Callable[[], T_Result],
        maps_or_directions: typing.Callable[[], T_Result],
        movie_showtimes: typing.Callable[[], T_Result],
        sports_updates: typing.Callable[[], T_Result],
        news_updates: typing.Callable[[], T_Result],
        songs_and_artists: typing.Callable[[], T_Result],
        translations: typing.Callable[[], T_Result],
        answers_to_questions: typing.Callable[[], T_Result],
        settings_links: typing.Callable[[], T_Result],
        reservation_updates: typing.Callable[[], T_Result],
        deprecated_feedback_requests: typing.Callable[[], T_Result],
        feedback_requests: typing.Callable[[], T_Result],
        actions_on_google: typing.Callable[[], T_Result],
        duo_missed_calls: typing.Callable[[], T_Result],
        home_automation: typing.Callable[[], T_Result],
        time_to_leave: typing.Callable[[], T_Result],
        commute: typing.Callable[[], T_Result],
        occasionally_repeated_actions: typing.Callable[[], T_Result],
        frequently_repeated_actions: typing.Callable[[], T_Result],
        aspire: typing.Callable[[], T_Result],
        assistant_driving_mode: typing.Callable[[], T_Result],
        discovery_default_priority: typing.Callable[[], T_Result],
        holiday_reminders: typing.Callable[[], T_Result],
        cross_device_timer: typing.Callable[[], T_Result],
        live_card: typing.Callable[[], T_Result],
        async_action: typing.Callable[[], T_Result],
        unit_testing: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.UNSPECIFIED:
            return unspecified()
        if (
            self
            is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.SYSTEM_REQUIRED_LOW_PRIORITY
        ):
            return system_required_low_priority()
        if (
            self
            is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.SYSTEM_REQUIRED_HIGH_PRIORITY
        ):
            return system_required_high_priority()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.DISCOVERY:
            return discovery()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.REALTIME_PROMOTIONAL:
            return realtime_promotional()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.SUBSCRIPTIONS:
            return subscriptions()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.FLIGHT_UPDATES:
            return flight_updates()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.TRANSPORT_UPDATES:
            return transport_updates()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.BILL_UPDATES:
            return bill_updates()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.PACKAGE_DELIVERY_UPDATES:
            return package_delivery_updates()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.EVENT_UPDATES:
            return event_updates()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.DUE_DATE_UPDATES:
            return due_date_updates()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.CELEBRATION_UPDATES:
            return celebration_updates()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.ROUTINE_UPDATES:
            return routine_updates()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.TASK_SUGGESTIONS:
            return task_suggestions()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.AT_A_PLACE:
            return at_a_place()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.APP_RECOMMENDATIONS:
            return app_recommendations()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.TRAVEL_UPDATES:
            return travel_updates()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.REMINDER_DUE:
            return reminder_due()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.NEW_REMINDER_ASSIGNMENT:
            return new_reminder_assignment()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.ASSIGNED_REMINDER_DUE:
            return assigned_reminder_due()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.ROUTINE_SETTINGS_UPDATES:
            return routine_settings_updates()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.MAPS_OR_DIRECTIONS:
            return maps_or_directions()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.MOVIE_SHOWTIMES:
            return movie_showtimes()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.SPORTS_UPDATES:
            return sports_updates()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.NEWS_UPDATES:
            return news_updates()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.SONGS_AND_ARTISTS:
            return songs_and_artists()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.TRANSLATIONS:
            return translations()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.ANSWERS_TO_QUESTIONS:
            return answers_to_questions()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.SETTINGS_LINKS:
            return settings_links()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.RESERVATION_UPDATES:
            return reservation_updates()
        if (
            self
            is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.DEPRECATED_FEEDBACK_REQUESTS
        ):
            return deprecated_feedback_requests()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.FEEDBACK_REQUESTS:
            return feedback_requests()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.ACTIONS_ON_GOOGLE:
            return actions_on_google()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.DUO_MISSED_CALLS:
            return duo_missed_calls()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.HOME_AUTOMATION:
            return home_automation()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.TIME_TO_LEAVE:
            return time_to_leave()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.COMMUTE:
            return commute()
        if (
            self
            is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.OCCASIONALLY_REPEATED_ACTIONS
        ):
            return occasionally_repeated_actions()
        if (
            self
            is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.FREQUENTLY_REPEATED_ACTIONS
        ):
            return frequently_repeated_actions()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.ASPIRE:
            return aspire()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.ASSISTANT_DRIVING_MODE:
            return assistant_driving_mode()
        if (
            self
            is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.DISCOVERY_DEFAULT_PRIORITY
        ):
            return discovery_default_priority()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.HOLIDAY_REMINDERS:
            return holiday_reminders()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.CROSS_DEVICE_TIMER:
            return cross_device_timer()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.LIVE_CARD:
            return live_card()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.ASYNC_ACTION:
            return async_action()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory.UNIT_TESTING:
            return unit_testing()
