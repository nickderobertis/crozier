

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SessionSdkCompactionEventsItemTrigger(enum.StrEnum):
    MANUAL = "manual"
    AUTO = "auto"

    def visit(self, manual: typing.Callable[[], T_Result], auto: typing.Callable[[], T_Result]) -> T_Result:
        if self is SessionSdkCompactionEventsItemTrigger.MANUAL:
            return manual()
        if self is SessionSdkCompactionEventsItemTrigger.AUTO:
            return auto()
