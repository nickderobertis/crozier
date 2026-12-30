

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AttemptTriggerMode(enum.StrEnum):
    INITIAL = "INITIAL"
    MANUAL = "MANUAL"
    AUTOMATIC = "AUTOMATIC"

    def visit(
        self,
        initial: typing.Callable[[], T_Result],
        manual: typing.Callable[[], T_Result],
        automatic: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AttemptTriggerMode.INITIAL:
            return initial()
        if self is AttemptTriggerMode.MANUAL:
            return manual()
        if self is AttemptTriggerMode.AUTOMATIC:
            return automatic()
