

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventSessionRetryAttemptPropertiesPhase(enum.StrEnum):
    REQUEST = "request"
    STREAM = "stream"

    def visit(self, request: typing.Callable[[], T_Result], stream: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventSessionRetryAttemptPropertiesPhase.REQUEST:
            return request()
        if self is EventSessionRetryAttemptPropertiesPhase.STREAM:
            return stream()
