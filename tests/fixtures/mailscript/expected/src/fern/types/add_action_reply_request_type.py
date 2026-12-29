

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AddActionReplyRequestType(enum.StrEnum):
    MAILSCRIPT_EMAIL = "mailscript-email"

    def visit(self, mailscript_email: typing.Callable[[], T_Result]) -> T_Result:
        if self is AddActionReplyRequestType.MAILSCRIPT_EMAIL:
            return mailscript_email()
