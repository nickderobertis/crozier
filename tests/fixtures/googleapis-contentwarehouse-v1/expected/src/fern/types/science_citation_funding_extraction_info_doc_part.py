

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ScienceCitationFundingExtractionInfoDocPart(enum.StrEnum):
    UNSPECIFIED_DOC_PART = "UNSPECIFIED_DOC_PART"
    DOC_PREFIX = "DOC_PREFIX"
    BEFORE_REFS = "BEFORE_REFS"
    AFTER_REFS = "AFTER_REFS"
    DOC_SUFFIX = "DOC_SUFFIX"
    ACK_SECTION = "ACK_SECTION"

    def visit(
        self,
        unspecified_doc_part: typing.Callable[[], T_Result],
        doc_prefix: typing.Callable[[], T_Result],
        before_refs: typing.Callable[[], T_Result],
        after_refs: typing.Callable[[], T_Result],
        doc_suffix: typing.Callable[[], T_Result],
        ack_section: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ScienceCitationFundingExtractionInfoDocPart.UNSPECIFIED_DOC_PART:
            return unspecified_doc_part()
        if self is ScienceCitationFundingExtractionInfoDocPart.DOC_PREFIX:
            return doc_prefix()
        if self is ScienceCitationFundingExtractionInfoDocPart.BEFORE_REFS:
            return before_refs()
        if self is ScienceCitationFundingExtractionInfoDocPart.AFTER_REFS:
            return after_refs()
        if self is ScienceCitationFundingExtractionInfoDocPart.DOC_SUFFIX:
            return doc_suffix()
        if self is ScienceCitationFundingExtractionInfoDocPart.ACK_SECTION:
            return ack_section()
