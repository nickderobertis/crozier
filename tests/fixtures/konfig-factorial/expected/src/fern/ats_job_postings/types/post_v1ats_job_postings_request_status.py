

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostV1AtsJobPostingsRequestStatus(enum.StrEnum):
    DRAFT = "draft"
    PUBLISHED = "published"
    UNLISTED = "unlisted"
    ARCHIVED = "archived"
    CANCELLED = "cancelled"

    def visit(
        self,
        draft: typing.Callable[[], T_Result],
        published: typing.Callable[[], T_Result],
        unlisted: typing.Callable[[], T_Result],
        archived: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PostV1AtsJobPostingsRequestStatus.DRAFT:
            return draft()
        if self is PostV1AtsJobPostingsRequestStatus.PUBLISHED:
            return published()
        if self is PostV1AtsJobPostingsRequestStatus.UNLISTED:
            return unlisted()
        if self is PostV1AtsJobPostingsRequestStatus.ARCHIVED:
            return archived()
        if self is PostV1AtsJobPostingsRequestStatus.CANCELLED:
            return cancelled()
