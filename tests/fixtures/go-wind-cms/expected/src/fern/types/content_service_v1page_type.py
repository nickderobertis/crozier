

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContentServiceV1PageType(enum.StrEnum):
    """
    页面类型（首页/404/普通页面等，影响路由和渲染逻辑）
    """

    PAGE_TYPE_UNSPECIFIED = "PAGE_TYPE_UNSPECIFIED"
    PAGE_TYPE_DEFAULT = "PAGE_TYPE_DEFAULT"
    PAGE_TYPE_HOME = "PAGE_TYPE_HOME"
    PAGE_TYPE_ERROR404 = "PAGE_TYPE_ERROR_404"
    PAGE_TYPE_ERROR500 = "PAGE_TYPE_ERROR_500"
    PAGE_TYPE_CUSTOM = "PAGE_TYPE_CUSTOM"

    def visit(
        self,
        page_type_unspecified: typing.Callable[[], T_Result],
        page_type_default: typing.Callable[[], T_Result],
        page_type_home: typing.Callable[[], T_Result],
        page_type_error404: typing.Callable[[], T_Result],
        page_type_error500: typing.Callable[[], T_Result],
        page_type_custom: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ContentServiceV1PageType.PAGE_TYPE_UNSPECIFIED:
            return page_type_unspecified()
        if self is ContentServiceV1PageType.PAGE_TYPE_DEFAULT:
            return page_type_default()
        if self is ContentServiceV1PageType.PAGE_TYPE_HOME:
            return page_type_home()
        if self is ContentServiceV1PageType.PAGE_TYPE_ERROR404:
            return page_type_error404()
        if self is ContentServiceV1PageType.PAGE_TYPE_ERROR500:
            return page_type_error500()
        if self is ContentServiceV1PageType.PAGE_TYPE_CUSTOM:
            return page_type_custom()
