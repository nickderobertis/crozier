

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StreamEventEvent(enum.StrEnum):
    METADATA = "metadata"
    VALUES = "values"
    UPDATES = "updates"
    MESSAGES = "messages"
    DEBUG = "debug"
    ERROR = "error"
    END = "end"

    def visit(
        self,
        metadata: typing.Callable[[], T_Result],
        values: typing.Callable[[], T_Result],
        updates: typing.Callable[[], T_Result],
        messages: typing.Callable[[], T_Result],
        debug: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
        end: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is StreamEventEvent.METADATA:
            return metadata()
        if self is StreamEventEvent.VALUES:
            return values()
        if self is StreamEventEvent.UPDATES:
            return updates()
        if self is StreamEventEvent.MESSAGES:
            return messages()
        if self is StreamEventEvent.DEBUG:
            return debug()
        if self is StreamEventEvent.ERROR:
            return error()
        if self is StreamEventEvent.END:
            return end()
