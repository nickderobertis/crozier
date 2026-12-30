

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SearchPolicyRankableSensitivitySensitivityMode(enum.StrEnum):
    """
    Key of a sensitivity.
    """

    UNKNOWN = "UNKNOWN"
    INIT = "INIT"
    NONE = "NONE"
    SEND_EMAIL = "SEND_EMAIL"
    SEARCH_EMAIL = "SEARCH_EMAIL"
    SENSITIVE_AOG_CONVERSATION = "SENSITIVE_AOG_CONVERSATION"
    SMART_HOME_PROVIDE_PIN = "SMART_HOME_PROVIDE_PIN"
    SEARCH_DRIVE = "SEARCH_DRIVE"
    READ_MESSAGE = "READ_MESSAGE"
    SEND_MESSAGE = "SEND_MESSAGE"
    BROADCAST = "BROADCAST"
    CALL = "CALL"
    NOTES_AND_LISTS = "NOTES_AND_LISTS"
    DEVICE_ACTIONS_AUTH = "DEVICE_ACTIONS_AUTH"
    INTERPRETER_MODE = "INTERPRETER_MODE"
    VOICE_MATCH_ENROLLMENT = "VOICE_MATCH_ENROLLMENT"
    REMINDERS = "REMINDERS"
    DESIGNED_FOR_FAMILY = "DESIGNED_FOR_FAMILY"
    CALENDAR = "CALENDAR"
    HEALTH_AND_FITNESS = "HEALTH_AND_FITNESS"
    MEDIA_PROVIDER_SPOTIFY = "MEDIA_PROVIDER_SPOTIFY"
    APP_ACTION_HEALTH = "APP_ACTION_HEALTH"
    DG_HOME_FEED = "DG_HOME_FEED"
    SEARCH_GSUITE = "SEARCH_GSUITE"
    ASSISTANT_SURVEY = "ASSISTANT_SURVEY"
    ASSISTANT_MEMORY = "ASSISTANT_MEMORY"
    DEPRECATED_SENSITIVE_HEALTH_CONVERSATION = "DEPRECATED_SENSITIVE_HEALTH_CONVERSATION"
    DEPRECATED_READ_CALENDAR = "DEPRECATED_READ_CALENDAR"
    DEPRECATED_WRITE_CALENDAR = "DEPRECATED_WRITE_CALENDAR"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        init: typing.Callable[[], T_Result],
        none: typing.Callable[[], T_Result],
        send_email: typing.Callable[[], T_Result],
        search_email: typing.Callable[[], T_Result],
        sensitive_aog_conversation: typing.Callable[[], T_Result],
        smart_home_provide_pin: typing.Callable[[], T_Result],
        search_drive: typing.Callable[[], T_Result],
        read_message: typing.Callable[[], T_Result],
        send_message: typing.Callable[[], T_Result],
        broadcast: typing.Callable[[], T_Result],
        call: typing.Callable[[], T_Result],
        notes_and_lists: typing.Callable[[], T_Result],
        device_actions_auth: typing.Callable[[], T_Result],
        interpreter_mode: typing.Callable[[], T_Result],
        voice_match_enrollment: typing.Callable[[], T_Result],
        reminders: typing.Callable[[], T_Result],
        designed_for_family: typing.Callable[[], T_Result],
        calendar: typing.Callable[[], T_Result],
        health_and_fitness: typing.Callable[[], T_Result],
        media_provider_spotify: typing.Callable[[], T_Result],
        app_action_health: typing.Callable[[], T_Result],
        dg_home_feed: typing.Callable[[], T_Result],
        search_gsuite: typing.Callable[[], T_Result],
        assistant_survey: typing.Callable[[], T_Result],
        assistant_memory: typing.Callable[[], T_Result],
        deprecated_sensitive_health_conversation: typing.Callable[[], T_Result],
        deprecated_read_calendar: typing.Callable[[], T_Result],
        deprecated_write_calendar: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SearchPolicyRankableSensitivitySensitivityMode.UNKNOWN:
            return unknown()
        if self is SearchPolicyRankableSensitivitySensitivityMode.INIT:
            return init()
        if self is SearchPolicyRankableSensitivitySensitivityMode.NONE:
            return none()
        if self is SearchPolicyRankableSensitivitySensitivityMode.SEND_EMAIL:
            return send_email()
        if self is SearchPolicyRankableSensitivitySensitivityMode.SEARCH_EMAIL:
            return search_email()
        if self is SearchPolicyRankableSensitivitySensitivityMode.SENSITIVE_AOG_CONVERSATION:
            return sensitive_aog_conversation()
        if self is SearchPolicyRankableSensitivitySensitivityMode.SMART_HOME_PROVIDE_PIN:
            return smart_home_provide_pin()
        if self is SearchPolicyRankableSensitivitySensitivityMode.SEARCH_DRIVE:
            return search_drive()
        if self is SearchPolicyRankableSensitivitySensitivityMode.READ_MESSAGE:
            return read_message()
        if self is SearchPolicyRankableSensitivitySensitivityMode.SEND_MESSAGE:
            return send_message()
        if self is SearchPolicyRankableSensitivitySensitivityMode.BROADCAST:
            return broadcast()
        if self is SearchPolicyRankableSensitivitySensitivityMode.CALL:
            return call()
        if self is SearchPolicyRankableSensitivitySensitivityMode.NOTES_AND_LISTS:
            return notes_and_lists()
        if self is SearchPolicyRankableSensitivitySensitivityMode.DEVICE_ACTIONS_AUTH:
            return device_actions_auth()
        if self is SearchPolicyRankableSensitivitySensitivityMode.INTERPRETER_MODE:
            return interpreter_mode()
        if self is SearchPolicyRankableSensitivitySensitivityMode.VOICE_MATCH_ENROLLMENT:
            return voice_match_enrollment()
        if self is SearchPolicyRankableSensitivitySensitivityMode.REMINDERS:
            return reminders()
        if self is SearchPolicyRankableSensitivitySensitivityMode.DESIGNED_FOR_FAMILY:
            return designed_for_family()
        if self is SearchPolicyRankableSensitivitySensitivityMode.CALENDAR:
            return calendar()
        if self is SearchPolicyRankableSensitivitySensitivityMode.HEALTH_AND_FITNESS:
            return health_and_fitness()
        if self is SearchPolicyRankableSensitivitySensitivityMode.MEDIA_PROVIDER_SPOTIFY:
            return media_provider_spotify()
        if self is SearchPolicyRankableSensitivitySensitivityMode.APP_ACTION_HEALTH:
            return app_action_health()
        if self is SearchPolicyRankableSensitivitySensitivityMode.DG_HOME_FEED:
            return dg_home_feed()
        if self is SearchPolicyRankableSensitivitySensitivityMode.SEARCH_GSUITE:
            return search_gsuite()
        if self is SearchPolicyRankableSensitivitySensitivityMode.ASSISTANT_SURVEY:
            return assistant_survey()
        if self is SearchPolicyRankableSensitivitySensitivityMode.ASSISTANT_MEMORY:
            return assistant_memory()
        if self is SearchPolicyRankableSensitivitySensitivityMode.DEPRECATED_SENSITIVE_HEALTH_CONVERSATION:
            return deprecated_sensitive_health_conversation()
        if self is SearchPolicyRankableSensitivitySensitivityMode.DEPRECATED_READ_CALENDAR:
            return deprecated_read_calendar()
        if self is SearchPolicyRankableSensitivitySensitivityMode.DEPRECATED_WRITE_CALENDAR:
            return deprecated_write_calendar()
