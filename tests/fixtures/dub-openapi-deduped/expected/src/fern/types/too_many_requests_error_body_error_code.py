

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TooManyRequestsErrorBodyErrorCode(enum.StrEnum):
    """
    A short code indicating the error code returned.
    """

    RATE_LIMIT_EXCEEDED = "rate_limit_exceeded"

    def visit(self, rate_limit_exceeded: typing.Callable[[], T_Result]) -> T_Result:
        if self is TooManyRequestsErrorBodyErrorCode.RATE_LIMIT_EXCEEDED:
            return rate_limit_exceeded()
