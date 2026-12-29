

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TrawlerMultiverseClientIdentifierTrafficType(enum.StrEnum):
    TRAFFIC_TYPE_UNSPECIFIED = "TRAFFIC_TYPE_UNSPECIFIED"
    TRAFFIC_TYPE_NO_FETCH = "TRAFFIC_TYPE_NO_FETCH"
    TRAFFIC_TYPE_ONEOFF_CRAWL = "TRAFFIC_TYPE_ONEOFF_CRAWL"
    TRAFFIC_TYPE_DISCOVERY = "TRAFFIC_TYPE_DISCOVERY"
    TRAFFIC_TYPE_REFRESH = "TRAFFIC_TYPE_REFRESH"

    def visit(
        self,
        traffic_type_unspecified: typing.Callable[[], T_Result],
        traffic_type_no_fetch: typing.Callable[[], T_Result],
        traffic_type_oneoff_crawl: typing.Callable[[], T_Result],
        traffic_type_discovery: typing.Callable[[], T_Result],
        traffic_type_refresh: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TrawlerMultiverseClientIdentifierTrafficType.TRAFFIC_TYPE_UNSPECIFIED:
            return traffic_type_unspecified()
        if self is TrawlerMultiverseClientIdentifierTrafficType.TRAFFIC_TYPE_NO_FETCH:
            return traffic_type_no_fetch()
        if self is TrawlerMultiverseClientIdentifierTrafficType.TRAFFIC_TYPE_ONEOFF_CRAWL:
            return traffic_type_oneoff_crawl()
        if self is TrawlerMultiverseClientIdentifierTrafficType.TRAFFIC_TYPE_DISCOVERY:
            return traffic_type_discovery()
        if self is TrawlerMultiverseClientIdentifierTrafficType.TRAFFIC_TYPE_REFRESH:
            return traffic_type_refresh()
