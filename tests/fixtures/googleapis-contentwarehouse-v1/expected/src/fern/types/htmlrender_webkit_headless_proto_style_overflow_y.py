

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HtmlrenderWebkitHeadlessProtoStyleOverflowY(enum.StrEnum):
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
        if self is HtmlrenderWebkitHeadlessProtoStyleOverflowY.OVISIBLE:
            return ovisible()
        if self is HtmlrenderWebkitHeadlessProtoStyleOverflowY.OHIDDEN:
            return ohidden()
        if self is HtmlrenderWebkitHeadlessProtoStyleOverflowY.OSCROLL:
            return oscroll()
        if self is HtmlrenderWebkitHeadlessProtoStyleOverflowY.OAUTO:
            return oauto()
        if self is HtmlrenderWebkitHeadlessProtoStyleOverflowY.OOVERLAY:
            return ooverlay()
        if self is HtmlrenderWebkitHeadlessProtoStyleOverflowY.OMARQUEE:
            return omarquee()
