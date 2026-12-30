

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiCoreTypesCalendarEventHabitStatus(enum.StrEnum):
    """
    Optional status for this habit event instance.
    """

    UNKNOWN_STATUS = "UNKNOWN_STATUS"
    ACTIVE = "ACTIVE"
    DEFERRAL_REQUESTED = "DEFERRAL_REQUESTED"
    COMPLETE = "COMPLETE"
    UNDEFERRABLE = "UNDEFERRABLE"

    def visit(
        self,
        unknown_status: typing.Callable[[], T_Result],
        active: typing.Callable[[], T_Result],
        deferral_requested: typing.Callable[[], T_Result],
        complete: typing.Callable[[], T_Result],
        undeferrable: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiCoreTypesCalendarEventHabitStatus.UNKNOWN_STATUS:
            return unknown_status()
        if self is AssistantApiCoreTypesCalendarEventHabitStatus.ACTIVE:
            return active()
        if self is AssistantApiCoreTypesCalendarEventHabitStatus.DEFERRAL_REQUESTED:
            return deferral_requested()
        if self is AssistantApiCoreTypesCalendarEventHabitStatus.COMPLETE:
            return complete()
        if self is AssistantApiCoreTypesCalendarEventHabitStatus.UNDEFERRABLE:
            return undeferrable()
