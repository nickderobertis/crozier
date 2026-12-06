

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeServerEventRateLimitsUpdatedRateLimitsItemName(enum.StrEnum):
    """
    The name of the rate limit (`requests`, `tokens`).
    """

    REQUESTS = "requests"
    TOKENS = "tokens"

    def visit(self, requests: typing.Callable[[], T_Result], tokens: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeServerEventRateLimitsUpdatedRateLimitsItemName.REQUESTS:
            return requests()
        if self is RealtimeServerEventRateLimitsUpdatedRateLimitsItemName.TOKENS:
            return tokens()
