

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiCoreTypesCalendarEventAttendeeResponseStatus(enum.StrEnum):
    """
    Attendees response status.
    """

    RESPONSE_STATUS_UNSPECIFIED = "RESPONSE_STATUS_UNSPECIFIED"
    NEEDS_ACTION = "NEEDS_ACTION"
    DECLINED = "DECLINED"
    TENTATIVE = "TENTATIVE"
    ACCEPTED = "ACCEPTED"

    def visit(
        self,
        response_status_unspecified: typing.Callable[[], T_Result],
        needs_action: typing.Callable[[], T_Result],
        declined: typing.Callable[[], T_Result],
        tentative: typing.Callable[[], T_Result],
        accepted: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiCoreTypesCalendarEventAttendeeResponseStatus.RESPONSE_STATUS_UNSPECIFIED:
            return response_status_unspecified()
        if self is AssistantApiCoreTypesCalendarEventAttendeeResponseStatus.NEEDS_ACTION:
            return needs_action()
        if self is AssistantApiCoreTypesCalendarEventAttendeeResponseStatus.DECLINED:
            return declined()
        if self is AssistantApiCoreTypesCalendarEventAttendeeResponseStatus.TENTATIVE:
            return tentative()
        if self is AssistantApiCoreTypesCalendarEventAttendeeResponseStatus.ACCEPTED:
            return accepted()
