

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CommentServiceV1CommentStatus(enum.StrEnum):
    """
    评论状态
    """

    STATUS_UNSPECIFIED = "STATUS_UNSPECIFIED"
    STATUS_PENDING = "STATUS_PENDING"
    STATUS_APPROVED = "STATUS_APPROVED"
    STATUS_REJECTED = "STATUS_REJECTED"
    STATUS_SPAM = "STATUS_SPAM"

    def visit(
        self,
        status_unspecified: typing.Callable[[], T_Result],
        status_pending: typing.Callable[[], T_Result],
        status_approved: typing.Callable[[], T_Result],
        status_rejected: typing.Callable[[], T_Result],
        status_spam: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CommentServiceV1CommentStatus.STATUS_UNSPECIFIED:
            return status_unspecified()
        if self is CommentServiceV1CommentStatus.STATUS_PENDING:
            return status_pending()
        if self is CommentServiceV1CommentStatus.STATUS_APPROVED:
            return status_approved()
        if self is CommentServiceV1CommentStatus.STATUS_REJECTED:
            return status_rejected()
        if self is CommentServiceV1CommentStatus.STATUS_SPAM:
            return status_spam()
