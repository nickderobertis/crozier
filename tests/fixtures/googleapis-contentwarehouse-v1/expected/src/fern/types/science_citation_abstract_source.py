

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ScienceCitationAbstractSource(enum.StrEnum):
    NO_ABSTRACT = "NO_ABSTRACT"
    METADATA_ABSTRACT = "METADATA_ABSTRACT"
    LABELED_HTML_ABSTRACT = "LABELED_HTML_ABSTRACT"
    LABELED_PDF_ABSTRACT = "LABELED_PDF_ABSTRACT"
    UNLABELED_HTML_ABSTRACT = "UNLABELED_HTML_ABSTRACT"
    UNLABELED_PDF_ABSTRACT = "UNLABELED_PDF_ABSTRACT"
    HTML_TEXT_BLOCK = "HTML_TEXT_BLOCK"
    PDF_TEXT_BLOCK = "PDF_TEXT_BLOCK"

    def visit(
        self,
        no_abstract: typing.Callable[[], T_Result],
        metadata_abstract: typing.Callable[[], T_Result],
        labeled_html_abstract: typing.Callable[[], T_Result],
        labeled_pdf_abstract: typing.Callable[[], T_Result],
        unlabeled_html_abstract: typing.Callable[[], T_Result],
        unlabeled_pdf_abstract: typing.Callable[[], T_Result],
        html_text_block: typing.Callable[[], T_Result],
        pdf_text_block: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ScienceCitationAbstractSource.NO_ABSTRACT:
            return no_abstract()
        if self is ScienceCitationAbstractSource.METADATA_ABSTRACT:
            return metadata_abstract()
        if self is ScienceCitationAbstractSource.LABELED_HTML_ABSTRACT:
            return labeled_html_abstract()
        if self is ScienceCitationAbstractSource.LABELED_PDF_ABSTRACT:
            return labeled_pdf_abstract()
        if self is ScienceCitationAbstractSource.UNLABELED_HTML_ABSTRACT:
            return unlabeled_html_abstract()
        if self is ScienceCitationAbstractSource.UNLABELED_PDF_ABSTRACT:
            return unlabeled_pdf_abstract()
        if self is ScienceCitationAbstractSource.HTML_TEXT_BLOCK:
            return html_text_block()
        if self is ScienceCitationAbstractSource.PDF_TEXT_BLOCK:
            return pdf_text_block()
