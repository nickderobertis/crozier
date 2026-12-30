

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityNsrNsrDataSiteChunkSource(enum.StrEnum):
    """
    These are only annotated in the Goldmine NSR annotator.
    """

    SITE_CHUNK_SOURCE_UNKNOWN = "SITE_CHUNK_SOURCE_UNKNOWN"
    SITE_CHUNK_SOURCE_HOST_V2 = "SITE_CHUNK_SOURCE_HOST_V2"
    SITE_CHUNK_SOURCE_BREADCRUMBS = "SITE_CHUNK_SOURCE_BREADCRUMBS"
    SITE_CHUNK_SOURCE_AUTHOR = "SITE_CHUNK_SOURCE_AUTHOR"
    SITE_CHUNK_SOURCE_COOKBOOK = "SITE_CHUNK_SOURCE_COOKBOOK"
    SITE_CHUNK_SOURCE_CRAWLED_SELLER_DATA = "SITE_CHUNK_SOURCE_CRAWLED_SELLER_DATA"
    SITE_CHUNK_SOURCE_FALLBACK = "SITE_CHUNK_SOURCE_FALLBACK"
    SITE_CHUNK_SOURCE_UV_CHUNK = "SITE_CHUNK_SOURCE_UV_CHUNK"

    def visit(
        self,
        site_chunk_source_unknown: typing.Callable[[], T_Result],
        site_chunk_source_host_v2: typing.Callable[[], T_Result],
        site_chunk_source_breadcrumbs: typing.Callable[[], T_Result],
        site_chunk_source_author: typing.Callable[[], T_Result],
        site_chunk_source_cookbook: typing.Callable[[], T_Result],
        site_chunk_source_crawled_seller_data: typing.Callable[[], T_Result],
        site_chunk_source_fallback: typing.Callable[[], T_Result],
        site_chunk_source_uv_chunk: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QualityNsrNsrDataSiteChunkSource.SITE_CHUNK_SOURCE_UNKNOWN:
            return site_chunk_source_unknown()
        if self is QualityNsrNsrDataSiteChunkSource.SITE_CHUNK_SOURCE_HOST_V2:
            return site_chunk_source_host_v2()
        if self is QualityNsrNsrDataSiteChunkSource.SITE_CHUNK_SOURCE_BREADCRUMBS:
            return site_chunk_source_breadcrumbs()
        if self is QualityNsrNsrDataSiteChunkSource.SITE_CHUNK_SOURCE_AUTHOR:
            return site_chunk_source_author()
        if self is QualityNsrNsrDataSiteChunkSource.SITE_CHUNK_SOURCE_COOKBOOK:
            return site_chunk_source_cookbook()
        if self is QualityNsrNsrDataSiteChunkSource.SITE_CHUNK_SOURCE_CRAWLED_SELLER_DATA:
            return site_chunk_source_crawled_seller_data()
        if self is QualityNsrNsrDataSiteChunkSource.SITE_CHUNK_SOURCE_FALLBACK:
            return site_chunk_source_fallback()
        if self is QualityNsrNsrDataSiteChunkSource.SITE_CHUNK_SOURCE_UV_CHUNK:
            return site_chunk_source_uv_chunk()
