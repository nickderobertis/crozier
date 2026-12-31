

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiPolicyStatusAppIdResponseStatus(enum.StrEnum):
    IDLE = "idle"
    FETCHING = "fetching"
    SUMMARISING = "summarising"
    ERROR = "error"
    DONE = "done"

    def visit(
        self,
        idle: typing.Callable[[], T_Result],
        fetching: typing.Callable[[], T_Result],
        summarising: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
        done: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetApiPolicyStatusAppIdResponseStatus.IDLE:
            return idle()
        if self is GetApiPolicyStatusAppIdResponseStatus.FETCHING:
            return fetching()
        if self is GetApiPolicyStatusAppIdResponseStatus.SUMMARISING:
            return summarising()
        if self is GetApiPolicyStatusAppIdResponseStatus.ERROR:
            return error()
        if self is GetApiPolicyStatusAppIdResponseStatus.DONE:
            return done()
