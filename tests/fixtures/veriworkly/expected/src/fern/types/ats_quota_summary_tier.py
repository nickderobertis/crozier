

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AtsQuotaSummaryTier(enum.StrEnum):
    ANONYMOUS = "anonymous"
    FREE = "free"
    SUBSCRIBER = "subscriber"

    def visit(
        self,
        anonymous: typing.Callable[[], T_Result],
        free: typing.Callable[[], T_Result],
        subscriber: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AtsQuotaSummaryTier.ANONYMOUS:
            return anonymous()
        if self is AtsQuotaSummaryTier.FREE:
            return free()
        if self is AtsQuotaSummaryTier.SUBSCRIBER:
            return subscriber()
