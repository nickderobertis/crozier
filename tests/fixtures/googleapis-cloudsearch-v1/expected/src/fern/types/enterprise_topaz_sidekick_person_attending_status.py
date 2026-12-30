

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnterpriseTopazSidekickPersonAttendingStatus(enum.StrEnum):
    """
    Attendance status of the person when included in a meeting event.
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
        if self is EnterpriseTopazSidekickPersonAttendingStatus.AWAITING:
            return awaiting()
        if self is EnterpriseTopazSidekickPersonAttendingStatus.YES:
            return yes()
        if self is EnterpriseTopazSidekickPersonAttendingStatus.NO:
            return no()
        if self is EnterpriseTopazSidekickPersonAttendingStatus.MAYBE:
            return maybe()
