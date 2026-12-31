

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutV1AtsJobPostingsIdRequestStatus(enum.StrEnum):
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
        if self is PutV1AtsJobPostingsIdRequestStatus.DRAFT:
            return draft()
        if self is PutV1AtsJobPostingsIdRequestStatus.PUBLISHED:
            return published()
        if self is PutV1AtsJobPostingsIdRequestStatus.UNLISTED:
            return unlisted()
        if self is PutV1AtsJobPostingsIdRequestStatus.ARCHIVED:
            return archived()
        if self is PutV1AtsJobPostingsIdRequestStatus.CANCELLED:
            return cancelled()
