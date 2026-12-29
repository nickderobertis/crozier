

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContentServiceV1PostStatus(enum.StrEnum):
    """
    帖子状态
    """

    POST_STATUS_UNSPECIFIED = "POST_STATUS_UNSPECIFIED"
    POST_STATUS_DRAFT = "POST_STATUS_DRAFT"
    POST_STATUS_PUBLISHED = "POST_STATUS_PUBLISHED"
    POST_STATUS_SCHEDULED = "POST_STATUS_SCHEDULED"
    POST_STATUS_TRASHED = "POST_STATUS_TRASHED"

    def visit(
        self,
        post_status_unspecified: typing.Callable[[], T_Result],
        post_status_draft: typing.Callable[[], T_Result],
        post_status_published: typing.Callable[[], T_Result],
        post_status_scheduled: typing.Callable[[], T_Result],
        post_status_trashed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ContentServiceV1PostStatus.POST_STATUS_UNSPECIFIED:
            return post_status_unspecified()
        if self is ContentServiceV1PostStatus.POST_STATUS_DRAFT:
            return post_status_draft()
        if self is ContentServiceV1PostStatus.POST_STATUS_PUBLISHED:
            return post_status_published()
        if self is ContentServiceV1PostStatus.POST_STATUS_SCHEDULED:
            return post_status_scheduled()
        if self is ContentServiceV1PostStatus.POST_STATUS_TRASHED:
            return post_status_trashed()
