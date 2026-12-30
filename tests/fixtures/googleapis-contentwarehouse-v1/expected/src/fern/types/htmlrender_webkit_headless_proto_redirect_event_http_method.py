

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HtmlrenderWebkitHeadlessProtoRedirectEventHttpMethod(enum.StrEnum):
    """
    The HTTP method of the request for the redirect target.
    """

    OTHER_HTTP_METHOD = "OTHER_HTTP_METHOD"
    GET = "GET"
    POST = "POST"

    def visit(
        self,
        other_http_method: typing.Callable[[], T_Result],
        get: typing.Callable[[], T_Result],
        post: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HtmlrenderWebkitHeadlessProtoRedirectEventHttpMethod.OTHER_HTTP_METHOD:
            return other_http_method()
        if self is HtmlrenderWebkitHeadlessProtoRedirectEventHttpMethod.GET:
            return get()
        if self is HtmlrenderWebkitHeadlessProtoRedirectEventHttpMethod.POST:
            return post()
