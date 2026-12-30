

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiCoreTypesCalendarEventMeetingContactSource(enum.StrEnum):
    SOURCE_UNSPECIFIED = "SOURCE_UNSPECIFIED"
    STRUCTURED_DATA = "STRUCTURED_DATA"
    UNSTRUCTURED_DATA = "UNSTRUCTURED_DATA"

    def visit(
        self,
        source_unspecified: typing.Callable[[], T_Result],
        structured_data: typing.Callable[[], T_Result],
        unstructured_data: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiCoreTypesCalendarEventMeetingContactSource.SOURCE_UNSPECIFIED:
            return source_unspecified()
        if self is AssistantApiCoreTypesCalendarEventMeetingContactSource.STRUCTURED_DATA:
            return structured_data()
        if self is AssistantApiCoreTypesCalendarEventMeetingContactSource.UNSTRUCTURED_DATA:
            return unstructured_data()
