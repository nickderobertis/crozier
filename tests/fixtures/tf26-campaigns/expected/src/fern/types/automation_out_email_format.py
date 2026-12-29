

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AutomationOutEmailFormat(enum.StrEnum):
    PDF = "pdf"
    DOCX = "docx"

    def visit(self, pdf: typing.Callable[[], T_Result], docx: typing.Callable[[], T_Result]) -> T_Result:
        if self is AutomationOutEmailFormat.PDF:
            return pdf()
        if self is AutomationOutEmailFormat.DOCX:
            return docx()
