

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeServerEventRateLimitsUpdatedType(enum.StrEnum):
    """
    The event type, must be `rate_limits.updated`.
    """

    RATE_LIMITS_UPDATED = "rate_limits.updated"

    def visit(self, rate_limits_updated: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeServerEventRateLimitsUpdatedType.RATE_LIMITS_UPDATED:
            return rate_limits_updated()
