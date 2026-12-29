

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AddActionSendRequestType(enum.StrEnum):
    MAILSCRIPT_EMAIL = "mailscript-email"

    def visit(self, mailscript_email: typing.Callable[[], T_Result]) -> T_Result:
        if self is AddActionSendRequestType.MAILSCRIPT_EMAIL:
            return mailscript_email()
