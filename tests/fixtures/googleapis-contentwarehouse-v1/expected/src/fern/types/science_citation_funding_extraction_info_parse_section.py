

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ScienceCitationFundingExtractionInfoParseSection(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    ACKNOWLEDGEMENT = "ACKNOWLEDGEMENT"
    FOOTNOTE = "FOOTNOTE"
    NEAR_REFS = "NEAR_REFS"
    BODY = "BODY"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        acknowledgement: typing.Callable[[], T_Result],
        footnote: typing.Callable[[], T_Result],
        near_refs: typing.Callable[[], T_Result],
        body: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ScienceCitationFundingExtractionInfoParseSection.UNKNOWN:
            return unknown()
        if self is ScienceCitationFundingExtractionInfoParseSection.ACKNOWLEDGEMENT:
            return acknowledgement()
        if self is ScienceCitationFundingExtractionInfoParseSection.FOOTNOTE:
            return footnote()
        if self is ScienceCitationFundingExtractionInfoParseSection.NEAR_REFS:
            return near_refs()
        if self is ScienceCitationFundingExtractionInfoParseSection.BODY:
            return body()
