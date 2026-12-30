

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeGraphTripleProvenanceSourceCategory(enum.StrEnum):
    """
    Used to measure impact of 3P contributions. See go/ke-metrics.
    """

    THIRD_PARTY = "THIRD_PARTY"
    CURATION = "CURATION"
    PARTNER_FEED = "PARTNER_FEED"
    EXTRACTION = "EXTRACTION"

    def visit(
        self,
        third_party: typing.Callable[[], T_Result],
        curation: typing.Callable[[], T_Result],
        partner_feed: typing.Callable[[], T_Result],
        extraction: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KnowledgeGraphTripleProvenanceSourceCategory.THIRD_PARTY:
            return third_party()
        if self is KnowledgeGraphTripleProvenanceSourceCategory.CURATION:
            return curation()
        if self is KnowledgeGraphTripleProvenanceSourceCategory.PARTNER_FEED:
            return partner_feed()
        if self is KnowledgeGraphTripleProvenanceSourceCategory.EXTRACTION:
            return extraction()
