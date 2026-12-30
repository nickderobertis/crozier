

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiCoreTypesCalendarEventMeetingContactDialInNumberClassesItem(enum.StrEnum):
    NUMBER_CLASS_UNSPECIFIED = "NUMBER_CLASS_UNSPECIFIED"
    LOW_COST = "LOW_COST"
    HIGH_COST = "HIGH_COST"
    LEGACY = "LEGACY"

    def visit(
        self,
        number_class_unspecified: typing.Callable[[], T_Result],
        low_cost: typing.Callable[[], T_Result],
        high_cost: typing.Callable[[], T_Result],
        legacy: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiCoreTypesCalendarEventMeetingContactDialInNumberClassesItem.NUMBER_CLASS_UNSPECIFIED:
            return number_class_unspecified()
        if self is AssistantApiCoreTypesCalendarEventMeetingContactDialInNumberClassesItem.LOW_COST:
            return low_cost()
        if self is AssistantApiCoreTypesCalendarEventMeetingContactDialInNumberClassesItem.HIGH_COST:
            return high_cost()
        if self is AssistantApiCoreTypesCalendarEventMeetingContactDialInNumberClassesItem.LEGACY:
            return legacy()
