

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TrawlerTrawlerPrivateFetchReplyDataCacheHitType(enum.StrEnum):
    """
    Only set if the fetch uses cache content (is_cache_fetch is true).
    """

    CACHE_HIT_NONE = "CACHE_HIT_NONE"
    FETCHER_IN_MEMORY_HIT = "FETCHER_IN_MEMORY_HIT"
    CACHE_PROXY_CACHE_SERVER_HIT = "CACHE_PROXY_CACHE_SERVER_HIT"
    CACHE_PROXY_LARGE_STORE_HIT = "CACHE_PROXY_LARGE_STORE_HIT"
    CACHE_SERVER_HIT = "CACHE_SERVER_HIT"

    def visit(
        self,
        cache_hit_none: typing.Callable[[], T_Result],
        fetcher_in_memory_hit: typing.Callable[[], T_Result],
        cache_proxy_cache_server_hit: typing.Callable[[], T_Result],
        cache_proxy_large_store_hit: typing.Callable[[], T_Result],
        cache_server_hit: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TrawlerTrawlerPrivateFetchReplyDataCacheHitType.CACHE_HIT_NONE:
            return cache_hit_none()
        if self is TrawlerTrawlerPrivateFetchReplyDataCacheHitType.FETCHER_IN_MEMORY_HIT:
            return fetcher_in_memory_hit()
        if self is TrawlerTrawlerPrivateFetchReplyDataCacheHitType.CACHE_PROXY_CACHE_SERVER_HIT:
            return cache_proxy_cache_server_hit()
        if self is TrawlerTrawlerPrivateFetchReplyDataCacheHitType.CACHE_PROXY_LARGE_STORE_HIT:
            return cache_proxy_large_store_hit()
        if self is TrawlerTrawlerPrivateFetchReplyDataCacheHitType.CACHE_SERVER_HIT:
            return cache_server_hit()
