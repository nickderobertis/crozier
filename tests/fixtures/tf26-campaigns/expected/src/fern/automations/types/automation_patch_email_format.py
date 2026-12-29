

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class AutomationPatchEmailFormat(enum.StrEnum):
    PDF = "pdf"
    DOCX = "docx"

    def visit(self, pdf: typing.Callable[[], T_Result], docx: typing.Callable[[], T_Result]) -> T_Result:
        if self is AutomationPatchEmailFormat.PDF:
            return pdf()
        if self is AutomationPatchEmailFormat.DOCX:
            return docx()
