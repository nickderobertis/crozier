

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LogsProtoIndexingCrawlerIdCrawlerIdProtoCountry(enum.StrEnum):
    """
    The country to crawl the country from, defaults to the default non-specified crawling node (which is interpreted by most web-servers as USA). When specified, the crawling will fetch the document from a node in that country instead.
    """

    NO_COUNTRY = "NO_COUNTRY"
    AUSTRALIA = "AUSTRALIA"
    CANADA = "CANADA"
    GREAT_BRITAIN = "GREAT_BRITAIN"
    MEXICO = "MEXICO"
    RUSSIA = "RUSSIA"

    def visit(
        self,
        no_country: typing.Callable[[], T_Result],
        australia: typing.Callable[[], T_Result],
        canada: typing.Callable[[], T_Result],
        great_britain: typing.Callable[[], T_Result],
        mexico: typing.Callable[[], T_Result],
        russia: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoCountry.NO_COUNTRY:
            return no_country()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoCountry.AUSTRALIA:
            return australia()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoCountry.CANADA:
            return canada()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoCountry.GREAT_BRITAIN:
            return great_britain()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoCountry.MEXICO:
            return mexico()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoCountry.RUSSIA:
            return russia()
