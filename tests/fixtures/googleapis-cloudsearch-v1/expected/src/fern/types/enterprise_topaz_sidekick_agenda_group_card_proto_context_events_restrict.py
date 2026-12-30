

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnterpriseTopazSidekickAgendaGroupCardProtoContextEventsRestrict(enum.StrEnum):
    """
    Represents restrictions applied to the events requested in the user's query.
    """

    NONE = "NONE"
    NEXT_MEETING = "NEXT_MEETING"

    def visit(self, none: typing.Callable[[], T_Result], next_meeting: typing.Callable[[], T_Result]) -> T_Result:
        if self is EnterpriseTopazSidekickAgendaGroupCardProtoContextEventsRestrict.NONE:
            return none()
        if self is EnterpriseTopazSidekickAgendaGroupCardProtoContextEventsRestrict.NEXT_MEETING:
            return next_meeting()
