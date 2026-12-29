

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImageRepositoryAmarnaStatusReason(enum.StrEnum):
    NOT_REJECTED = "NOT_REJECTED"
    INVALID_MEDIA = "INVALID_MEDIA"
    TERMINAL_CRAWL_ERROR = "TERMINAL_CRAWL_ERROR"
    LOW_PRIORITY_REFERRER = "LOW_PRIORITY_REFERRER"
    REMOVED_BY_CLIENT_REQUEST = "REMOVED_BY_CLIENT_REQUEST"
    XROBOTED = "XROBOTED"
    CONTENT_PROCESSING_ERROR = "CONTENT_PROCESSING_ERROR"
    MISSING_DOCID = "MISSING_DOCID"
    ROBOTED = "ROBOTED"
    UNWANTED_CONTENT = "UNWANTED_CONTENT"
    NOT_A_VIDEO = "NOT_A_VIDEO"
    INDEXING_DELAY = "INDEXING_DELAY"

    def visit(
        self,
        not_rejected: typing.Callable[[], T_Result],
        invalid_media: typing.Callable[[], T_Result],
        terminal_crawl_error: typing.Callable[[], T_Result],
        low_priority_referrer: typing.Callable[[], T_Result],
        removed_by_client_request: typing.Callable[[], T_Result],
        xroboted: typing.Callable[[], T_Result],
        content_processing_error: typing.Callable[[], T_Result],
        missing_docid: typing.Callable[[], T_Result],
        roboted: typing.Callable[[], T_Result],
        unwanted_content: typing.Callable[[], T_Result],
        not_a_video: typing.Callable[[], T_Result],
        indexing_delay: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ImageRepositoryAmarnaStatusReason.NOT_REJECTED:
            return not_rejected()
        if self is ImageRepositoryAmarnaStatusReason.INVALID_MEDIA:
            return invalid_media()
        if self is ImageRepositoryAmarnaStatusReason.TERMINAL_CRAWL_ERROR:
            return terminal_crawl_error()
        if self is ImageRepositoryAmarnaStatusReason.LOW_PRIORITY_REFERRER:
            return low_priority_referrer()
        if self is ImageRepositoryAmarnaStatusReason.REMOVED_BY_CLIENT_REQUEST:
            return removed_by_client_request()
        if self is ImageRepositoryAmarnaStatusReason.XROBOTED:
            return xroboted()
        if self is ImageRepositoryAmarnaStatusReason.CONTENT_PROCESSING_ERROR:
            return content_processing_error()
        if self is ImageRepositoryAmarnaStatusReason.MISSING_DOCID:
            return missing_docid()
        if self is ImageRepositoryAmarnaStatusReason.ROBOTED:
            return roboted()
        if self is ImageRepositoryAmarnaStatusReason.UNWANTED_CONTENT:
            return unwanted_content()
        if self is ImageRepositoryAmarnaStatusReason.NOT_A_VIDEO:
            return not_a_video()
        if self is ImageRepositoryAmarnaStatusReason.INDEXING_DELAY:
            return indexing_delay()
