

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IndexingEmbeddedContentRenderCacheStatsRenderCache(enum.StrEnum):
    UNKNOWN_CACHE = "UNKNOWN_CACHE"
    CACHE_MISS = "CACHE_MISS"
    CACHE_SKIPPED = "CACHE_SKIPPED"
    ARECA_CACHE = "ARECA_CACHE"
    CRAWLED_SIMHASH_CACHE = "CRAWLED_SIMHASH_CACHE"

    def visit(
        self,
        unknown_cache: typing.Callable[[], T_Result],
        cache_miss: typing.Callable[[], T_Result],
        cache_skipped: typing.Callable[[], T_Result],
        areca_cache: typing.Callable[[], T_Result],
        crawled_simhash_cache: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IndexingEmbeddedContentRenderCacheStatsRenderCache.UNKNOWN_CACHE:
            return unknown_cache()
        if self is IndexingEmbeddedContentRenderCacheStatsRenderCache.CACHE_MISS:
            return cache_miss()
        if self is IndexingEmbeddedContentRenderCacheStatsRenderCache.CACHE_SKIPPED:
            return cache_skipped()
        if self is IndexingEmbeddedContentRenderCacheStatsRenderCache.ARECA_CACHE:
            return areca_cache()
        if self is IndexingEmbeddedContentRenderCacheStatsRenderCache.CRAWLED_SIMHASH_CACHE:
            return crawled_simhash_cache()
