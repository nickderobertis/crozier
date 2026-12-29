

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IngestSourceType(enum.StrEnum):
    """
    Where the ingested document came from (display + future per-source handling).
    """

    PASTED = "pasted"
    LINKEDIN_PDF = "linkedin-pdf"
    CV_PDF = "cv-pdf"
    OTHER = "other"

    def visit(
        self,
        pasted: typing.Callable[[], T_Result],
        linkedin_pdf: typing.Callable[[], T_Result],
        cv_pdf: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IngestSourceType.PASTED:
            return pasted()
        if self is IngestSourceType.LINKEDIN_PDF:
            return linkedin_pdf()
        if self is IngestSourceType.CV_PDF:
            return cv_pdf()
        if self is IngestSourceType.OTHER:
            return other()
