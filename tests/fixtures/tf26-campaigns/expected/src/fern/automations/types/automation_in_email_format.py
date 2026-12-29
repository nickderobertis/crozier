

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class AutomationInEmailFormat(enum.StrEnum):
    PDF = "pdf"
    DOCX = "docx"

    def visit(self, pdf: typing.Callable[[], T_Result], docx: typing.Callable[[], T_Result]) -> T_Result:
        if self is AutomationInEmailFormat.PDF:
            return pdf()
        if self is AutomationInEmailFormat.DOCX:
            return docx()
