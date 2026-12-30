

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction(enum.StrEnum):
    UNKNOWN_ACTION = "UNKNOWN_ACTION"
    REPLY_TO_BROADCAST = "REPLY_TO_BROADCAST"
    INITIATE_CALL = "INITIATE_CALL"
    SEARCH_EMAIL = "SEARCH_EMAIL"
    SEND_SMS = "SEND_SMS"
    SEND_MESSAGE = "SEND_MESSAGE"
    SEND_EMAIL = "SEND_EMAIL"
    SEND_CHAT_MESSAGE = "SEND_CHAT_MESSAGE"
    VIEW_AGENDA = "VIEW_AGENDA"
    SHOW_CALENDAR_EVENT = "SHOW_CALENDAR_EVENT"
    ADD_CALENDAR_EVENT = "ADD_CALENDAR_EVENT"
    DELETE_CALENDAR_EVENT = "DELETE_CALENDAR_EVENT"
    MODIFY_CALENDAR_EVENT = "MODIFY_CALENDAR_EVENT"
    SEARCH_CALENDAR = "SEARCH_CALENDAR"
    SEARCH_TEXT_MESSAGE = "SEARCH_TEXT_MESSAGE"
    REPLY_TO_MESSAGE = "REPLY_TO_MESSAGE"
    REPLY_TO_NOTIFICATION = "REPLY_TO_NOTIFICATION"
    READ_MESSAGE_NOTIFICATION = "READ_MESSAGE_NOTIFICATION"
    REPLY_TO_READ_MESSAGE_NOTIFICATION = "REPLY_TO_READ_MESSAGE_NOTIFICATION"
    SEARCH_GMAIL = "SEARCH_GMAIL"
    YOUTUBE_KIDS = "YOUTUBE_KIDS"
    SEND_DIGITAL_OBJECT = "SEND_DIGITAL_OBJECT"
    SEND_FEEDBACK = "SEND_FEEDBACK"
    SHARE_PHOTO = "SHARE_PHOTO"
    SHARE_VIDEO = "SHARE_VIDEO"
    SHARE_MUSIC = "SHARE_MUSIC"
    SHARE_SCREENSHOT = "SHARE_SCREENSHOT"
    SHARE_WEBPAGE = "SHARE_WEBPAGE"
    REDIAL_CALL = "REDIAL_CALL"
    RETURN_CALL = "RETURN_CALL"
    RETURN_MISSED_CALL = "RETURN_MISSED_CALL"
    ROUTINE = "ROUTINE"
    ROUTINE_INVOCATION = "ROUTINE_INVOCATION"
    DIAL_INTO_MEETING = "DIAL_INTO_MEETING"
    SHARE_DIGITAL_OBJECT = "SHARE_DIGITAL_OBJECT"
    COMPOSE_EMAIL = "COMPOSE_EMAIL"
    FIND_ON_APP_OR_BROWSER = "FIND_ON_APP_OR_BROWSER"
    KEYBOARD_DICTATION = "KEYBOARD_DICTATION"
    SEARCH_GSUITE = "SEARCH_GSUITE"
    JOIN_MEETING = "JOIN_MEETING"
    CREATE_MEETING = "CREATE_MEETING"
    CREATE_MEMORY = "CREATE_MEMORY"
    IN_CALL_PUNT = "IN_CALL_PUNT"
    TELL_MY_FAMILY = "TELL_MY_FAMILY"
    ADD_REMINDER = "ADD_REMINDER"
    SHOW_REMINDER = "SHOW_REMINDER"
    UPDATE_REMINDER = "UPDATE_REMINDER"
    DELETE_REMINDER = "DELETE_REMINDER"
    SHOW_LIST = "SHOW_LIST"
    MODIFY_LIST = "MODIFY_LIST"
    SHOW_NOTE = "SHOW_NOTE"
    MODIFY_NOTE = "MODIFY_NOTE"
    READ_SLEEP = "READ_SLEEP"
    WRITE_SLEEP = "WRITE_SLEEP"
    READ_ACTIVITY = "READ_ACTIVITY"
    WRITE_ACTIVITY = "WRITE_ACTIVITY"
    READ_NUTRITION = "READ_NUTRITION"
    WRITE_NUTRITION = "WRITE_NUTRITION"
    READ_WELLNESS = "READ_WELLNESS"
    WRITE_WELLNESS = "WRITE_WELLNESS"
    MAKE_BROADCAST = "MAKE_BROADCAST"

    def visit(
        self,
        unknown_action: typing.Callable[[], T_Result],
        reply_to_broadcast: typing.Callable[[], T_Result],
        initiate_call: typing.Callable[[], T_Result],
        search_email: typing.Callable[[], T_Result],
        send_sms: typing.Callable[[], T_Result],
        send_message: typing.Callable[[], T_Result],
        send_email: typing.Callable[[], T_Result],
        send_chat_message: typing.Callable[[], T_Result],
        view_agenda: typing.Callable[[], T_Result],
        show_calendar_event: typing.Callable[[], T_Result],
        add_calendar_event: typing.Callable[[], T_Result],
        delete_calendar_event: typing.Callable[[], T_Result],
        modify_calendar_event: typing.Callable[[], T_Result],
        search_calendar: typing.Callable[[], T_Result],
        search_text_message: typing.Callable[[], T_Result],
        reply_to_message: typing.Callable[[], T_Result],
        reply_to_notification: typing.Callable[[], T_Result],
        read_message_notification: typing.Callable[[], T_Result],
        reply_to_read_message_notification: typing.Callable[[], T_Result],
        search_gmail: typing.Callable[[], T_Result],
        youtube_kids: typing.Callable[[], T_Result],
        send_digital_object: typing.Callable[[], T_Result],
        send_feedback: typing.Callable[[], T_Result],
        share_photo: typing.Callable[[], T_Result],
        share_video: typing.Callable[[], T_Result],
        share_music: typing.Callable[[], T_Result],
        share_screenshot: typing.Callable[[], T_Result],
        share_webpage: typing.Callable[[], T_Result],
        redial_call: typing.Callable[[], T_Result],
        return_call: typing.Callable[[], T_Result],
        return_missed_call: typing.Callable[[], T_Result],
        routine: typing.Callable[[], T_Result],
        routine_invocation: typing.Callable[[], T_Result],
        dial_into_meeting: typing.Callable[[], T_Result],
        share_digital_object: typing.Callable[[], T_Result],
        compose_email: typing.Callable[[], T_Result],
        find_on_app_or_browser: typing.Callable[[], T_Result],
        keyboard_dictation: typing.Callable[[], T_Result],
        search_gsuite: typing.Callable[[], T_Result],
        join_meeting: typing.Callable[[], T_Result],
        create_meeting: typing.Callable[[], T_Result],
        create_memory: typing.Callable[[], T_Result],
        in_call_punt: typing.Callable[[], T_Result],
        tell_my_family: typing.Callable[[], T_Result],
        add_reminder: typing.Callable[[], T_Result],
        show_reminder: typing.Callable[[], T_Result],
        update_reminder: typing.Callable[[], T_Result],
        delete_reminder: typing.Callable[[], T_Result],
        show_list: typing.Callable[[], T_Result],
        modify_list: typing.Callable[[], T_Result],
        show_note: typing.Callable[[], T_Result],
        modify_note: typing.Callable[[], T_Result],
        read_sleep: typing.Callable[[], T_Result],
        write_sleep: typing.Callable[[], T_Result],
        read_activity: typing.Callable[[], T_Result],
        write_activity: typing.Callable[[], T_Result],
        read_nutrition: typing.Callable[[], T_Result],
        write_nutrition: typing.Callable[[], T_Result],
        read_wellness: typing.Callable[[], T_Result],
        write_wellness: typing.Callable[[], T_Result],
        make_broadcast: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.UNKNOWN_ACTION:
            return unknown_action()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.REPLY_TO_BROADCAST:
            return reply_to_broadcast()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.INITIATE_CALL:
            return initiate_call()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.SEARCH_EMAIL:
            return search_email()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.SEND_SMS:
            return send_sms()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.SEND_MESSAGE:
            return send_message()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.SEND_EMAIL:
            return send_email()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.SEND_CHAT_MESSAGE:
            return send_chat_message()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.VIEW_AGENDA:
            return view_agenda()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.SHOW_CALENDAR_EVENT:
            return show_calendar_event()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.ADD_CALENDAR_EVENT:
            return add_calendar_event()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.DELETE_CALENDAR_EVENT:
            return delete_calendar_event()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.MODIFY_CALENDAR_EVENT:
            return modify_calendar_event()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.SEARCH_CALENDAR:
            return search_calendar()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.SEARCH_TEXT_MESSAGE:
            return search_text_message()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.REPLY_TO_MESSAGE:
            return reply_to_message()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.REPLY_TO_NOTIFICATION:
            return reply_to_notification()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.READ_MESSAGE_NOTIFICATION:
            return read_message_notification()
        if (
            self
            is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.REPLY_TO_READ_MESSAGE_NOTIFICATION
        ):
            return reply_to_read_message_notification()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.SEARCH_GMAIL:
            return search_gmail()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.YOUTUBE_KIDS:
            return youtube_kids()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.SEND_DIGITAL_OBJECT:
            return send_digital_object()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.SEND_FEEDBACK:
            return send_feedback()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.SHARE_PHOTO:
            return share_photo()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.SHARE_VIDEO:
            return share_video()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.SHARE_MUSIC:
            return share_music()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.SHARE_SCREENSHOT:
            return share_screenshot()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.SHARE_WEBPAGE:
            return share_webpage()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.REDIAL_CALL:
            return redial_call()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.RETURN_CALL:
            return return_call()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.RETURN_MISSED_CALL:
            return return_missed_call()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.ROUTINE:
            return routine()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.ROUTINE_INVOCATION:
            return routine_invocation()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.DIAL_INTO_MEETING:
            return dial_into_meeting()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.SHARE_DIGITAL_OBJECT:
            return share_digital_object()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.COMPOSE_EMAIL:
            return compose_email()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.FIND_ON_APP_OR_BROWSER:
            return find_on_app_or_browser()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.KEYBOARD_DICTATION:
            return keyboard_dictation()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.SEARCH_GSUITE:
            return search_gsuite()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.JOIN_MEETING:
            return join_meeting()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.CREATE_MEETING:
            return create_meeting()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.CREATE_MEMORY:
            return create_memory()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.IN_CALL_PUNT:
            return in_call_punt()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.TELL_MY_FAMILY:
            return tell_my_family()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.ADD_REMINDER:
            return add_reminder()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.SHOW_REMINDER:
            return show_reminder()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.UPDATE_REMINDER:
            return update_reminder()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.DELETE_REMINDER:
            return delete_reminder()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.SHOW_LIST:
            return show_list()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.MODIFY_LIST:
            return modify_list()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.SHOW_NOTE:
            return show_note()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.MODIFY_NOTE:
            return modify_note()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.READ_SLEEP:
            return read_sleep()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.WRITE_SLEEP:
            return write_sleep()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.READ_ACTIVITY:
            return read_activity()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.WRITE_ACTIVITY:
            return write_activity()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.READ_NUTRITION:
            return read_nutrition()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.WRITE_NUTRITION:
            return write_nutrition()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.READ_WELLNESS:
            return read_wellness()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.WRITE_WELLNESS:
            return write_wellness()
        if self is KnowledgeAnswersSensitivityMyActivityPolicyMyActivityRedactedAction.MAKE_BROADCAST:
            return make_broadcast()
