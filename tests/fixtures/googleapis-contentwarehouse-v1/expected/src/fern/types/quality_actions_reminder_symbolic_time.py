

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityActionsReminderSymbolicTime(enum.StrEnum):
    UNSET = "UNSET"
    MORNING = "MORNING"
    AFTERNOON = "AFTERNOON"
    EVENING = "EVENING"
    NIGHT = "NIGHT"

    def visit(
        self,
        unset: typing.Callable[[], T_Result],
        morning: typing.Callable[[], T_Result],
        afternoon: typing.Callable[[], T_Result],
        evening: typing.Callable[[], T_Result],
        night: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QualityActionsReminderSymbolicTime.UNSET:
            return unset()
        if self is QualityActionsReminderSymbolicTime.MORNING:
            return morning()
        if self is QualityActionsReminderSymbolicTime.AFTERNOON:
            return afternoon()
        if self is QualityActionsReminderSymbolicTime.EVENING:
            return evening()
        if self is QualityActionsReminderSymbolicTime.NIGHT:
            return night()
