

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TrawlerTrawlerPrivateFetchReplyDataProducer(enum.StrEnum):
    """
    Note TrawlerPrivateFetchReplyData is never sent back to clients. The following field is just for Trawler and Multiverse internal tracking, and clients should not look at this field at all.
    """

    UNKNOWN_SUBSYSTEM_NAME = "UNKNOWN_SUBSYSTEM_NAME"
    TRAWLER_HARPOON_FETCHER = "TRAWLER_HARPOON_FETCHER"
    WEBMIRROR_DISPATCHER = "WEBMIRROR_DISPATCHER"
    WEBMIRROR_CRAWL_ENGINE = "WEBMIRROR_CRAWL_ENGINE"
    MULTIVERSE_TRAWLER_FETCHPROXY = "MULTIVERSE_TRAWLER_FETCHPROXY"
    MULTIVERSE_FRONTEND_SERVER = "MULTIVERSE_FRONTEND_SERVER"

    def visit(
        self,
        unknown_subsystem_name: typing.Callable[[], T_Result],
        trawler_harpoon_fetcher: typing.Callable[[], T_Result],
        webmirror_dispatcher: typing.Callable[[], T_Result],
        webmirror_crawl_engine: typing.Callable[[], T_Result],
        multiverse_trawler_fetchproxy: typing.Callable[[], T_Result],
        multiverse_frontend_server: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TrawlerTrawlerPrivateFetchReplyDataProducer.UNKNOWN_SUBSYSTEM_NAME:
            return unknown_subsystem_name()
        if self is TrawlerTrawlerPrivateFetchReplyDataProducer.TRAWLER_HARPOON_FETCHER:
            return trawler_harpoon_fetcher()
        if self is TrawlerTrawlerPrivateFetchReplyDataProducer.WEBMIRROR_DISPATCHER:
            return webmirror_dispatcher()
        if self is TrawlerTrawlerPrivateFetchReplyDataProducer.WEBMIRROR_CRAWL_ENGINE:
            return webmirror_crawl_engine()
        if self is TrawlerTrawlerPrivateFetchReplyDataProducer.MULTIVERSE_TRAWLER_FETCHPROXY:
            return multiverse_trawler_fetchproxy()
        if self is TrawlerTrawlerPrivateFetchReplyDataProducer.MULTIVERSE_FRONTEND_SERVER:
            return multiverse_frontend_server()
