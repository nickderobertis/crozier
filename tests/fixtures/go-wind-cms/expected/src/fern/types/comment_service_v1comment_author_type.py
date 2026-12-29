

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CommentServiceV1CommentAuthorType(enum.StrEnum):
    """
    作者类型（用于前端高亮管理员回复）
    """

    AUTHOR_TYPE_UNSPECIFIED = "AUTHOR_TYPE_UNSPECIFIED"
    AUTHOR_TYPE_GUEST = "AUTHOR_TYPE_GUEST"
    AUTHOR_TYPE_USER = "AUTHOR_TYPE_USER"
    AUTHOR_TYPE_ADMIN = "AUTHOR_TYPE_ADMIN"
    AUTHOR_TYPE_MODERATOR = "AUTHOR_TYPE_MODERATOR"

    def visit(
        self,
        author_type_unspecified: typing.Callable[[], T_Result],
        author_type_guest: typing.Callable[[], T_Result],
        author_type_user: typing.Callable[[], T_Result],
        author_type_admin: typing.Callable[[], T_Result],
        author_type_moderator: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CommentServiceV1CommentAuthorType.AUTHOR_TYPE_UNSPECIFIED:
            return author_type_unspecified()
        if self is CommentServiceV1CommentAuthorType.AUTHOR_TYPE_GUEST:
            return author_type_guest()
        if self is CommentServiceV1CommentAuthorType.AUTHOR_TYPE_USER:
            return author_type_user()
        if self is CommentServiceV1CommentAuthorType.AUTHOR_TYPE_ADMIN:
            return author_type_admin()
        if self is CommentServiceV1CommentAuthorType.AUTHOR_TYPE_MODERATOR:
            return author_type_moderator()
