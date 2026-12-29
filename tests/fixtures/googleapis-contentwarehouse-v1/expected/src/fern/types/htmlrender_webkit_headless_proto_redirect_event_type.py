

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HtmlrenderWebkitHeadlessProtoRedirectEventType(enum.StrEnum):
    UNKNOWN_REDIRECT_TYPE = "UNKNOWN_REDIRECT_TYPE"
    HTTP = "HTTP"
    SCRIPT = "SCRIPT"
    REFRESH = "REFRESH"

    def visit(
        self,
        unknown_redirect_type: typing.Callable[[], T_Result],
        http: typing.Callable[[], T_Result],
        script: typing.Callable[[], T_Result],
        refresh: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HtmlrenderWebkitHeadlessProtoRedirectEventType.UNKNOWN_REDIRECT_TYPE:
            return unknown_redirect_type()
        if self is HtmlrenderWebkitHeadlessProtoRedirectEventType.HTTP:
            return http()
        if self is HtmlrenderWebkitHeadlessProtoRedirectEventType.SCRIPT:
            return script()
        if self is HtmlrenderWebkitHeadlessProtoRedirectEventType.REFRESH:
            return refresh()
