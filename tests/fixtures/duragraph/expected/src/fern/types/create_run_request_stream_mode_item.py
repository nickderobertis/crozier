

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CreateRunRequestStreamModeItem(enum.StrEnum):
    VALUES = "values"
    UPDATES = "updates"
    MESSAGES = "messages"
    MESSAGES_TUPLE = "messages-tuple"
    DEBUG = "debug"
    EVENTS = "events"
    CUSTOM = "custom"

    def visit(
        self,
        values: typing.Callable[[], T_Result],
        updates: typing.Callable[[], T_Result],
        messages: typing.Callable[[], T_Result],
        messages_tuple: typing.Callable[[], T_Result],
        debug: typing.Callable[[], T_Result],
        events: typing.Callable[[], T_Result],
        custom: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CreateRunRequestStreamModeItem.VALUES:
            return values()
        if self is CreateRunRequestStreamModeItem.UPDATES:
            return updates()
        if self is CreateRunRequestStreamModeItem.MESSAGES:
            return messages()
        if self is CreateRunRequestStreamModeItem.MESSAGES_TUPLE:
            return messages_tuple()
        if self is CreateRunRequestStreamModeItem.DEBUG:
            return debug()
        if self is CreateRunRequestStreamModeItem.EVENTS:
            return events()
        if self is CreateRunRequestStreamModeItem.CUSTOM:
            return custom()
