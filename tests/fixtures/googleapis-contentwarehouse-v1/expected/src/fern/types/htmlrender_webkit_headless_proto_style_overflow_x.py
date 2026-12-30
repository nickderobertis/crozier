

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HtmlrenderWebkitHeadlessProtoStyleOverflowX(enum.StrEnum):
    OVISIBLE = "OVISIBLE"
    OHIDDEN = "OHIDDEN"
    OSCROLL = "OSCROLL"
    OAUTO = "OAUTO"
    OOVERLAY = "OOVERLAY"
    OMARQUEE = "OMARQUEE"

    def visit(
        self,
        ovisible: typing.Callable[[], T_Result],
        ohidden: typing.Callable[[], T_Result],
        oscroll: typing.Callable[[], T_Result],
        oauto: typing.Callable[[], T_Result],
        ooverlay: typing.Callable[[], T_Result],
        omarquee: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HtmlrenderWebkitHeadlessProtoStyleOverflowX.OVISIBLE:
            return ovisible()
        if self is HtmlrenderWebkitHeadlessProtoStyleOverflowX.OHIDDEN:
            return ohidden()
        if self is HtmlrenderWebkitHeadlessProtoStyleOverflowX.OSCROLL:
            return oscroll()
        if self is HtmlrenderWebkitHeadlessProtoStyleOverflowX.OAUTO:
            return oauto()
        if self is HtmlrenderWebkitHeadlessProtoStyleOverflowX.OOVERLAY:
            return ooverlay()
        if self is HtmlrenderWebkitHeadlessProtoStyleOverflowX.OMARQUEE:
            return omarquee()
