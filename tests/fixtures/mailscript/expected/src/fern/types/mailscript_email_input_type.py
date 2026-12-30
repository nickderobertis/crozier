

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MailscriptEmailInputType(enum.StrEnum):
    MAILESCRIPT_EMAIL = "mailescript-email"

    def visit(self, mailescript_email: typing.Callable[[], T_Result]) -> T_Result:
        if self is MailscriptEmailInputType.MAILESCRIPT_EMAIL:
            return mailescript_email()
