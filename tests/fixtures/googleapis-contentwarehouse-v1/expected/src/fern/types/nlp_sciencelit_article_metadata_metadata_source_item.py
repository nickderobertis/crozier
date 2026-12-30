

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSciencelitArticleMetadataMetadataSourceItem(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    PUBMED = "PUBMED"
    PMC = "PMC"
    SCHOLAR = "SCHOLAR"
    CORD = "CORD"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        pubmed: typing.Callable[[], T_Result],
        pmc: typing.Callable[[], T_Result],
        scholar: typing.Callable[[], T_Result],
        cord: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSciencelitArticleMetadataMetadataSourceItem.UNKNOWN:
            return unknown()
        if self is NlpSciencelitArticleMetadataMetadataSourceItem.PUBMED:
            return pubmed()
        if self is NlpSciencelitArticleMetadataMetadataSourceItem.PMC:
            return pmc()
        if self is NlpSciencelitArticleMetadataMetadataSourceItem.SCHOLAR:
            return scholar()
        if self is NlpSciencelitArticleMetadataMetadataSourceItem.CORD:
            return cord()
