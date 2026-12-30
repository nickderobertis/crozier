

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContentServiceV1PageStatus(enum.StrEnum):
    """
    页面状态
    """

    PAGE_STATUS_UNSPECIFIED = "PAGE_STATUS_UNSPECIFIED"
    PAGE_STATUS_DRAFT = "PAGE_STATUS_DRAFT"
    PAGE_STATUS_PUBLISHED = "PAGE_STATUS_PUBLISHED"
    PAGE_STATUS_ARCHIVED = "PAGE_STATUS_ARCHIVED"

    def visit(
        self,
        page_status_unspecified: typing.Callable[[], T_Result],
        page_status_draft: typing.Callable[[], T_Result],
        page_status_published: typing.Callable[[], T_Result],
        page_status_archived: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ContentServiceV1PageStatus.PAGE_STATUS_UNSPECIFIED:
            return page_status_unspecified()
        if self is ContentServiceV1PageStatus.PAGE_STATUS_DRAFT:
            return page_status_draft()
        if self is ContentServiceV1PageStatus.PAGE_STATUS_PUBLISHED:
            return page_status_published()
        if self is ContentServiceV1PageStatus.PAGE_STATUS_ARCHIVED:
            return page_status_archived()
