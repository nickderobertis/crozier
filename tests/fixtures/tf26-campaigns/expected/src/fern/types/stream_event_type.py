

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StreamEventType(enum.StrEnum):
    STATUS = "status"
    TOKEN = "token"
    CITATION = "citation"
    TOOL_CALL = "tool_call"
    SAVED_VIEW = "saved_view"
    AUTOMATION = "automation"
    DONE = "done"
    ERROR = "error"

    def visit(
        self,
        status: typing.Callable[[], T_Result],
        token: typing.Callable[[], T_Result],
        citation: typing.Callable[[], T_Result],
        tool_call: typing.Callable[[], T_Result],
        saved_view: typing.Callable[[], T_Result],
        automation: typing.Callable[[], T_Result],
        done: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is StreamEventType.STATUS:
            return status()
        if self is StreamEventType.TOKEN:
            return token()
        if self is StreamEventType.CITATION:
            return citation()
        if self is StreamEventType.TOOL_CALL:
            return tool_call()
        if self is StreamEventType.SAVED_VIEW:
            return saved_view()
        if self is StreamEventType.AUTOMATION:
            return automation()
        if self is StreamEventType.DONE:
            return done()
        if self is StreamEventType.ERROR:
            return error()
