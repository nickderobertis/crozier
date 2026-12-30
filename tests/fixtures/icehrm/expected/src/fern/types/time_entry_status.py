

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TimeEntryStatus(enum.StrEnum):
    ACTIVE = "Active"
    INACTIVE = "Inactive"

    def visit(self, active: typing.Callable[[], T_Result], inactive: typing.Callable[[], T_Result]) -> T_Result:
        if self is TimeEntryStatus.ACTIVE:
            return active()
        if self is TimeEntryStatus.INACTIVE:
            return inactive()
