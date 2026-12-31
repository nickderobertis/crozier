

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SetStatusRequestBody(enum.StrEnum):
    START = "start"
    STOP = "stop"

    def visit(self, start: typing.Callable[[], T_Result], stop: typing.Callable[[], T_Result]) -> T_Result:
        if self is SetStatusRequestBody.START:
            return start()
        if self is SetStatusRequestBody.STOP:
            return stop()
