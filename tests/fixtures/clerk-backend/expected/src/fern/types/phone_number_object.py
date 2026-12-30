

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PhoneNumberObject(enum.StrEnum):
    """
    String representing the object's type. Objects of the same type share the same value.
    """

    PHONE_NUMBER = "phone_number"

    def visit(self, phone_number: typing.Callable[[], T_Result]) -> T_Result:
        if self is PhoneNumberObject.PHONE_NUMBER:
            return phone_number()
