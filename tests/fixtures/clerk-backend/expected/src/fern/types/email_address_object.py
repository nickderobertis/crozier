

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EmailAddressObject(enum.StrEnum):
    """
    String representing the object's type. Objects of the same type share the same value.
    """

    EMAIL_ADDRESS = "email_address"

    def visit(self, email_address: typing.Callable[[], T_Result]) -> T_Result:
        if self is EmailAddressObject.EMAIL_ADDRESS:
            return email_address()
