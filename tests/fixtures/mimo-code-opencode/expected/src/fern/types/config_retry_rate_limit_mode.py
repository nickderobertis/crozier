

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ConfigRetryRateLimitMode(enum.StrEnum):
    """
    bounded stops after maxRetries; persistent ignores the retry count and waits until cancellation or deadline
    """

    BOUNDED = "bounded"
    PERSISTENT = "persistent"

    def visit(self, bounded: typing.Callable[[], T_Result], persistent: typing.Callable[[], T_Result]) -> T_Result:
        if self is ConfigRetryRateLimitMode.BOUNDED:
            return bounded()
        if self is ConfigRetryRateLimitMode.PERSISTENT:
            return persistent()
