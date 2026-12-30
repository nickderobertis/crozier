

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class EmailSmsTemplatesUpdateTemplateByTypeAndSlugRequestTemplateType(enum.StrEnum):
    EMAIL = "email"
    SMS = "sms"

    def visit(self, email: typing.Callable[[], T_Result], sms: typing.Callable[[], T_Result]) -> T_Result:
        if self is EmailSmsTemplatesUpdateTemplateByTypeAndSlugRequestTemplateType.EMAIL:
            return email()
        if self is EmailSmsTemplatesUpdateTemplateByTypeAndSlugRequestTemplateType.SMS:
            return sms()
