

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StorageGraphBfgTripleProvenanceSourceCategoryItem(enum.StrEnum):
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
        if self is StorageGraphBfgTripleProvenanceSourceCategoryItem.THIRD_PARTY:
            return third_party()
        if self is StorageGraphBfgTripleProvenanceSourceCategoryItem.CURATION:
            return curation()
        if self is StorageGraphBfgTripleProvenanceSourceCategoryItem.PARTNER_FEED:
            return partner_feed()
        if self is StorageGraphBfgTripleProvenanceSourceCategoryItem.EXTRACTION:
            return extraction()
