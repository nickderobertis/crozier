

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class AutomationDescribeInEmailFormat(enum.StrEnum):
    PDF = "pdf"
    DOCX = "docx"

    def visit(self, pdf: typing.Callable[[], T_Result], docx: typing.Callable[[], T_Result]) -> T_Result:
        if self is AutomationDescribeInEmailFormat.PDF:
            return pdf()
        if self is AutomationDescribeInEmailFormat.DOCX:
            return docx()
