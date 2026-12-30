

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiCoreTypesCalendarEventParticipationResponse(enum.StrEnum):
    """
    The user's response (the owner of this copy of the event) to this event.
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
        if self is AssistantApiCoreTypesCalendarEventParticipationResponse.RESPONSE_STATUS_UNSPECIFIED:
            return response_status_unspecified()
        if self is AssistantApiCoreTypesCalendarEventParticipationResponse.NEEDS_ACTION:
            return needs_action()
        if self is AssistantApiCoreTypesCalendarEventParticipationResponse.DECLINED:
            return declined()
        if self is AssistantApiCoreTypesCalendarEventParticipationResponse.TENTATIVE:
            return tentative()
        if self is AssistantApiCoreTypesCalendarEventParticipationResponse.ACCEPTED:
            return accepted()
