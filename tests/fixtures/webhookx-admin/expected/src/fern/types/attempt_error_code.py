

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AttemptErrorCode(enum.StrEnum):
    TIMEOUT = "TIMEOUT"
    UNKNOWN = "UNKNOWN"
    ENDPOINT_DISABLED = "ENDPOINT_DISABLED"
    ENDPOINT_NOT_FOUND = "ENDPOINT_NOT_FOUND"
    EVENT_NOT_FOUND = "EVENT_NOT_FOUND"

    def visit(
        self,
        timeout: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
        endpoint_disabled: typing.Callable[[], T_Result],
        endpoint_not_found: typing.Callable[[], T_Result],
        event_not_found: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AttemptErrorCode.TIMEOUT:
            return timeout()
        if self is AttemptErrorCode.UNKNOWN:
            return unknown()
        if self is AttemptErrorCode.ENDPOINT_DISABLED:
            return endpoint_disabled()
        if self is AttemptErrorCode.ENDPOINT_NOT_FOUND:
            return endpoint_not_found()
        if self is AttemptErrorCode.EVENT_NOT_FOUND:
            return event_not_found()
