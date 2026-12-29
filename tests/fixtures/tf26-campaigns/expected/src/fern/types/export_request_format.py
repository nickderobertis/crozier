

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ExportRequestFormat(enum.StrEnum):
    CSV = "csv"
    XLSX = "xlsx"
    PDF = "pdf"
    DOCX = "docx"

    def visit(
        self,
        csv: typing.Callable[[], T_Result],
        xlsx: typing.Callable[[], T_Result],
        pdf: typing.Callable[[], T_Result],
        docx: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ExportRequestFormat.CSV:
            return csv()
        if self is ExportRequestFormat.XLSX:
            return xlsx()
        if self is ExportRequestFormat.PDF:
            return pdf()
        if self is ExportRequestFormat.DOCX:
            return docx()
