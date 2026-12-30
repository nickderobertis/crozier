

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CommentServiceV1CommentContentType(enum.StrEnum):
    """
    内容类型
    """

    CONTENT_TYPE_UNSPECIFIED = "CONTENT_TYPE_UNSPECIFIED"
    CONTENT_TYPE_POST = "CONTENT_TYPE_POST"
    CONTENT_TYPE_PAGE = "CONTENT_TYPE_PAGE"
    CONTENT_TYPE_PRODUCT = "CONTENT_TYPE_PRODUCT"

    def visit(
        self,
        content_type_unspecified: typing.Callable[[], T_Result],
        content_type_post: typing.Callable[[], T_Result],
        content_type_page: typing.Callable[[], T_Result],
        content_type_product: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CommentServiceV1CommentContentType.CONTENT_TYPE_UNSPECIFIED:
            return content_type_unspecified()
        if self is CommentServiceV1CommentContentType.CONTENT_TYPE_POST:
            return content_type_post()
        if self is CommentServiceV1CommentContentType.CONTENT_TYPE_PAGE:
            return content_type_page()
        if self is CommentServiceV1CommentContentType.CONTENT_TYPE_PRODUCT:
            return content_type_product()
