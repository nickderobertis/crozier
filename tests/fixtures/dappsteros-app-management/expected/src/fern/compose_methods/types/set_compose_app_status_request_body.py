

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class SetComposeAppStatusRequestBody(enum.StrEnum):
    START = "start"
    RESTART = "restart"
    STOP = "stop"

    def visit(
        self,
        start: typing.Callable[[], T_Result],
        restart: typing.Callable[[], T_Result],
        stop: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SetComposeAppStatusRequestBody.START:
            return start()
        if self is SetComposeAppStatusRequestBody.RESTART:
            return restart()
        if self is SetComposeAppStatusRequestBody.STOP:
            return stop()
