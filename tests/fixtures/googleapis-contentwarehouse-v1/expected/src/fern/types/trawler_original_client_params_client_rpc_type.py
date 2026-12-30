

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TrawlerOriginalClientParamsClientRpcType(enum.StrEnum):
    """
    through which RPC request
    """

    UNKNOWN_RPC = "UNKNOWN_RPC"
    PUSH_URL_TO_CRAWL = "PUSH_URL_TO_CRAWL"
    PUSH_BATCH_TO_CRAWL = "PUSH_BATCH_TO_CRAWL"
    CRAWL_URL = "CRAWL_URL"
    STREAM_FETCH_URL = "STREAM_FETCH_URL"
    LEGACY_STREAM_FETCH_URL = "LEGACY_STREAM_FETCH_URL"
    SUBSCRIBE_URL_ONCE = "SUBSCRIBE_URL_ONCE"
    FEEDS_TRANSFER = "FEEDS_TRANSFER"

    def visit(
        self,
        unknown_rpc: typing.Callable[[], T_Result],
        push_url_to_crawl: typing.Callable[[], T_Result],
        push_batch_to_crawl: typing.Callable[[], T_Result],
        crawl_url: typing.Callable[[], T_Result],
        stream_fetch_url: typing.Callable[[], T_Result],
        legacy_stream_fetch_url: typing.Callable[[], T_Result],
        subscribe_url_once: typing.Callable[[], T_Result],
        feeds_transfer: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TrawlerOriginalClientParamsClientRpcType.UNKNOWN_RPC:
            return unknown_rpc()
        if self is TrawlerOriginalClientParamsClientRpcType.PUSH_URL_TO_CRAWL:
            return push_url_to_crawl()
        if self is TrawlerOriginalClientParamsClientRpcType.PUSH_BATCH_TO_CRAWL:
            return push_batch_to_crawl()
        if self is TrawlerOriginalClientParamsClientRpcType.CRAWL_URL:
            return crawl_url()
        if self is TrawlerOriginalClientParamsClientRpcType.STREAM_FETCH_URL:
            return stream_fetch_url()
        if self is TrawlerOriginalClientParamsClientRpcType.LEGACY_STREAM_FETCH_URL:
            return legacy_stream_fetch_url()
        if self is TrawlerOriginalClientParamsClientRpcType.SUBSCRIBE_URL_ONCE:
            return subscribe_url_once()
        if self is TrawlerOriginalClientParamsClientRpcType.FEEDS_TRANSFER:
            return feeds_transfer()
