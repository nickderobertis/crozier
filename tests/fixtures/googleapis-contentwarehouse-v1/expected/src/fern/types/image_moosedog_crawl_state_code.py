

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImageMoosedogCrawlStateCode(enum.StrEnum):
    VALID_IMAGE = "VALID_IMAGE"
    INVALID_FETCH_REPLY = "INVALID_FETCH_REPLY"
    XROBOTED = "XROBOTED"
    URL_NOT_CRAWLED = "URL_NOT_CRAWLED"
    PARSE_ERROR = "PARSE_ERROR"
    INVALID_IMAGE = "INVALID_IMAGE"
    IMS_CRAWL_NOT_MODIFIED = "IMS_CRAWL_NOT_MODIFIED"
    EXPIRED_DISCOVERY_CRAWL = "EXPIRED_DISCOVERY_CRAWL"
    EXPIRED_FEED_CRAWL = "EXPIRED_FEED_CRAWL"
    EXPIRED_PRIORITY_FEED_CRAWL = "EXPIRED_PRIORITY_FEED_CRAWL"
    INVALID_URL = "INVALID_URL"
    VALID_VIDEO = "VALID_VIDEO"
    VALID_SWF = "VALID_SWF"
    VALID_SILVERLIGHT = "VALID_SILVERLIGHT"
    INVALID_VIDEO = "INVALID_VIDEO"
    TRUNCATED_CONTENTS = "TRUNCATED_CONTENTS"
    FAST_CRAWL_LOCK_ACQUIRE_FAILED = "FAST_CRAWL_LOCK_ACQUIRE_FAILED"
    FAST_CRAWL_TTL_EXPIRED = "FAST_CRAWL_TTL_EXPIRED"

    def visit(
        self,
        valid_image: typing.Callable[[], T_Result],
        invalid_fetch_reply: typing.Callable[[], T_Result],
        xroboted: typing.Callable[[], T_Result],
        url_not_crawled: typing.Callable[[], T_Result],
        parse_error: typing.Callable[[], T_Result],
        invalid_image: typing.Callable[[], T_Result],
        ims_crawl_not_modified: typing.Callable[[], T_Result],
        expired_discovery_crawl: typing.Callable[[], T_Result],
        expired_feed_crawl: typing.Callable[[], T_Result],
        expired_priority_feed_crawl: typing.Callable[[], T_Result],
        invalid_url: typing.Callable[[], T_Result],
        valid_video: typing.Callable[[], T_Result],
        valid_swf: typing.Callable[[], T_Result],
        valid_silverlight: typing.Callable[[], T_Result],
        invalid_video: typing.Callable[[], T_Result],
        truncated_contents: typing.Callable[[], T_Result],
        fast_crawl_lock_acquire_failed: typing.Callable[[], T_Result],
        fast_crawl_ttl_expired: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ImageMoosedogCrawlStateCode.VALID_IMAGE:
            return valid_image()
        if self is ImageMoosedogCrawlStateCode.INVALID_FETCH_REPLY:
            return invalid_fetch_reply()
        if self is ImageMoosedogCrawlStateCode.XROBOTED:
            return xroboted()
        if self is ImageMoosedogCrawlStateCode.URL_NOT_CRAWLED:
            return url_not_crawled()
        if self is ImageMoosedogCrawlStateCode.PARSE_ERROR:
            return parse_error()
        if self is ImageMoosedogCrawlStateCode.INVALID_IMAGE:
            return invalid_image()
        if self is ImageMoosedogCrawlStateCode.IMS_CRAWL_NOT_MODIFIED:
            return ims_crawl_not_modified()
        if self is ImageMoosedogCrawlStateCode.EXPIRED_DISCOVERY_CRAWL:
            return expired_discovery_crawl()
        if self is ImageMoosedogCrawlStateCode.EXPIRED_FEED_CRAWL:
            return expired_feed_crawl()
        if self is ImageMoosedogCrawlStateCode.EXPIRED_PRIORITY_FEED_CRAWL:
            return expired_priority_feed_crawl()
        if self is ImageMoosedogCrawlStateCode.INVALID_URL:
            return invalid_url()
        if self is ImageMoosedogCrawlStateCode.VALID_VIDEO:
            return valid_video()
        if self is ImageMoosedogCrawlStateCode.VALID_SWF:
            return valid_swf()
        if self is ImageMoosedogCrawlStateCode.VALID_SILVERLIGHT:
            return valid_silverlight()
        if self is ImageMoosedogCrawlStateCode.INVALID_VIDEO:
            return invalid_video()
        if self is ImageMoosedogCrawlStateCode.TRUNCATED_CONTENTS:
            return truncated_contents()
        if self is ImageMoosedogCrawlStateCode.FAST_CRAWL_LOCK_ACQUIRE_FAILED:
            return fast_crawl_lock_acquire_failed()
        if self is ImageMoosedogCrawlStateCode.FAST_CRAWL_TTL_EXPIRED:
            return fast_crawl_ttl_expired()
