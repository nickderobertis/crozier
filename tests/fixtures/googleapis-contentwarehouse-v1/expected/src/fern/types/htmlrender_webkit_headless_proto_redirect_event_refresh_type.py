

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HtmlrenderWebkitHeadlessProtoRedirectEventRefreshType(enum.StrEnum):
    HTTP_REFRESH = "HTTP_REFRESH"
    META_HTTP_EQUIV_REFRESH = "META_HTTP_EQUIV_REFRESH"

    def visit(
        self, http_refresh: typing.Callable[[], T_Result], meta_http_equiv_refresh: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is HtmlrenderWebkitHeadlessProtoRedirectEventRefreshType.HTTP_REFRESH:
            return http_refresh()
        if self is HtmlrenderWebkitHeadlessProtoRedirectEventRefreshType.META_HTTP_EQUIV_REFRESH:
            return meta_http_equiv_refresh()
