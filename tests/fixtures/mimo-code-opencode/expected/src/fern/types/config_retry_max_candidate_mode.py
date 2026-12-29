

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ConfigRetryMaxCandidateMode(enum.StrEnum):
    """
    bounded stops after maxRetries; persistent ignores the retry count and waits until cancellation or deadline
    """

    BOUNDED = "bounded"
    PERSISTENT = "persistent"

    def visit(self, bounded: typing.Callable[[], T_Result], persistent: typing.Callable[[], T_Result]) -> T_Result:
        if self is ConfigRetryMaxCandidateMode.BOUNDED:
            return bounded()
        if self is ConfigRetryMaxCandidateMode.PERSISTENT:
            return persistent()
