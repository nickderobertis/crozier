

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventSessionTryBestDetectedType(enum.StrEnum):
    SESSION_TRY_BEST_DETECTED = "session.try_best.detected"

    def visit(self, session_try_best_detected: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventSessionTryBestDetectedType.SESSION_TRY_BEST_DETECTED:
            return session_try_best_detected()
