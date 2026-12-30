

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ScienceCitationFundingExtractionInfoSource(enum.StrEnum):
    UNSPECIFIED = "UNSPECIFIED"
    HTML = "HTML"
    HTML_METADATA = "HTML_METADATA"
    PDF = "PDF"
    XML_METADATA = "XML_METADATA"
    XML_TEXT = "XML_TEXT"
    URL_BASED_FUNDING = "URL_BASED_FUNDING"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        html: typing.Callable[[], T_Result],
        html_metadata: typing.Callable[[], T_Result],
        pdf: typing.Callable[[], T_Result],
        xml_metadata: typing.Callable[[], T_Result],
        xml_text: typing.Callable[[], T_Result],
        url_based_funding: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ScienceCitationFundingExtractionInfoSource.UNSPECIFIED:
            return unspecified()
        if self is ScienceCitationFundingExtractionInfoSource.HTML:
            return html()
        if self is ScienceCitationFundingExtractionInfoSource.HTML_METADATA:
            return html_metadata()
        if self is ScienceCitationFundingExtractionInfoSource.PDF:
            return pdf()
        if self is ScienceCitationFundingExtractionInfoSource.XML_METADATA:
            return xml_metadata()
        if self is ScienceCitationFundingExtractionInfoSource.XML_TEXT:
            return xml_text()
        if self is ScienceCitationFundingExtractionInfoSource.URL_BASED_FUNDING:
            return url_based_funding()
