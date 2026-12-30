

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnterpriseTopazSidekickAgendaEntryCurrentUserAttendingStatus(enum.StrEnum):
    """
    Attendance status for the current user making the request. This is a convenience data member in order to avoid figuring out the same by iterating the invitee list above on the caller side.
    """

    AWAITING = "AWAITING"
    YES = "YES"
    NO = "NO"
    MAYBE = "MAYBE"

    def visit(
        self,
        awaiting: typing.Callable[[], T_Result],
        yes: typing.Callable[[], T_Result],
        no: typing.Callable[[], T_Result],
        maybe: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EnterpriseTopazSidekickAgendaEntryCurrentUserAttendingStatus.AWAITING:
            return awaiting()
        if self is EnterpriseTopazSidekickAgendaEntryCurrentUserAttendingStatus.YES:
            return yes()
        if self is EnterpriseTopazSidekickAgendaEntryCurrentUserAttendingStatus.NO:
            return no()
        if self is EnterpriseTopazSidekickAgendaEntryCurrentUserAttendingStatus.MAYBE:
            return maybe()
