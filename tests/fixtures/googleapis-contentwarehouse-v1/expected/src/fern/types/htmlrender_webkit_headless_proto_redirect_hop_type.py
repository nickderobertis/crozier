

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HtmlrenderWebkitHeadlessProtoRedirectHopType(enum.StrEnum):
    SERVER = "SERVER"
    CLIENT = "CLIENT"

    def visit(self, server: typing.Callable[[], T_Result], client: typing.Callable[[], T_Result]) -> T_Result:
        if self is HtmlrenderWebkitHeadlessProtoRedirectHopType.SERVER:
            return server()
        if self is HtmlrenderWebkitHeadlessProtoRedirectHopType.CLIENT:
            return client()
