

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RateLimitErrorTitle(enum.StrEnum):
    YOU_HAVE_EXCEEDED_THE_RATE_LIMIT_PLEASE_TRY_AGAIN_LATER = (
        "You have exceeded the rate limit. Please try again later."
    )

    def visit(self, you_have_exceeded_the_rate_limit_please_try_again_later: typing.Callable[[], T_Result]) -> T_Result:
        if self is RateLimitErrorTitle.YOU_HAVE_EXCEEDED_THE_RATE_LIMIT_PLEASE_TRY_AGAIN_LATER:
            return you_have_exceeded_the_rate_limit_please_try_again_later()
