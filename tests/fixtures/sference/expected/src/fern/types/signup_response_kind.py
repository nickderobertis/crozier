

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SignupResponseKind(enum.StrEnum):
    WAITLIST = "waitlist"
    INVITED = "invited"
    OPEN = "open"

    def visit(
        self,
        waitlist: typing.Callable[[], T_Result],
        invited: typing.Callable[[], T_Result],
        open: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SignupResponseKind.WAITLIST:
            return waitlist()
        if self is SignupResponseKind.INVITED:
            return invited()
        if self is SignupResponseKind.OPEN:
            return open()
