

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class EmailSmsTemplatesListSortedByPositionRequestTemplateType(enum.StrEnum):
    EMAIL = "email"
    SMS = "sms"

    def visit(self, email: typing.Callable[[], T_Result], sms: typing.Callable[[], T_Result]) -> T_Result:
        if self is EmailSmsTemplatesListSortedByPositionRequestTemplateType.EMAIL:
            return email()
        if self is EmailSmsTemplatesListSortedByPositionRequestTemplateType.SMS:
            return sms()
