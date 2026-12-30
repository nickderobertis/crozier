

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AddActionSmsRequestType(enum.StrEnum):
    SMS = "sms"

    def visit(self, sms: typing.Callable[[], T_Result]) -> T_Result:
        if self is AddActionSmsRequestType.SMS:
            return sms()
