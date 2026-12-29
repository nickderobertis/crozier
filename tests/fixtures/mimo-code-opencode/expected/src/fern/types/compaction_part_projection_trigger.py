

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CompactionPartProjectionTrigger(enum.StrEnum):
    MANUAL = "manual"
    AUTOMATIC = "automatic"
    PROVIDER_OVERFLOW = "provider-overflow"

    def visit(
        self,
        manual: typing.Callable[[], T_Result],
        automatic: typing.Callable[[], T_Result],
        provider_overflow: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CompactionPartProjectionTrigger.MANUAL:
            return manual()
        if self is CompactionPartProjectionTrigger.AUTOMATIC:
            return automatic()
        if self is CompactionPartProjectionTrigger.PROVIDER_OVERFLOW:
            return provider_overflow()
