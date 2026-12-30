

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnterpriseTopazSidekickMeetingNotesCardRequestCanCreateForItem(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    MYSELF = "MYSELF"
    ALL_ATTENDEES = "ALL_ATTENDEES"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        myself: typing.Callable[[], T_Result],
        all_attendees: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EnterpriseTopazSidekickMeetingNotesCardRequestCanCreateForItem.UNKNOWN:
            return unknown()
        if self is EnterpriseTopazSidekickMeetingNotesCardRequestCanCreateForItem.MYSELF:
            return myself()
        if self is EnterpriseTopazSidekickMeetingNotesCardRequestCanCreateForItem.ALL_ATTENDEES:
            return all_attendees()
