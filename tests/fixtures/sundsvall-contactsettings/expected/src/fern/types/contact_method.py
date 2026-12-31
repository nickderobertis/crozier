

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContactMethod(enum.StrEnum):
    """
    ContactMethod model
    """

    SMS = "SMS"
    EMAIL = "EMAIL"

    def visit(self, sms: typing.Callable[[], T_Result], email: typing.Callable[[], T_Result]) -> T_Result:
        if self is ContactMethod.SMS:
            return sms()
        if self is ContactMethod.EMAIL:
            return email()
