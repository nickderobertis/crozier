

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventSessionRetryAttemptType(enum.StrEnum):
    SESSION_RETRY_ATTEMPT = "session.retry.attempt"

    def visit(self, session_retry_attempt: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventSessionRetryAttemptType.SESSION_RETRY_ATTEMPT:
            return session_retry_attempt()
