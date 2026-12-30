

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HtmlrenderWebkitHeadlessProtoStyleBorderStyleTop(enum.StrEnum):
    BNONE = "BNONE"
    BHIDDEN = "BHIDDEN"
    INSET = "INSET"
    GROOVE = "GROOVE"
    RIDGE = "RIDGE"
    OUTSET = "OUTSET"
    DOTTED = "DOTTED"
    DASHED = "DASHED"
    SOLID = "SOLID"
    DOUBLE = "DOUBLE"

    def visit(
        self,
        bnone: typing.Callable[[], T_Result],
        bhidden: typing.Callable[[], T_Result],
        inset: typing.Callable[[], T_Result],
        groove: typing.Callable[[], T_Result],
        ridge: typing.Callable[[], T_Result],
        outset: typing.Callable[[], T_Result],
        dotted: typing.Callable[[], T_Result],
        dashed: typing.Callable[[], T_Result],
        solid: typing.Callable[[], T_Result],
        double: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleTop.BNONE:
            return bnone()
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleTop.BHIDDEN:
            return bhidden()
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleTop.INSET:
            return inset()
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleTop.GROOVE:
            return groove()
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleTop.RIDGE:
            return ridge()
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleTop.OUTSET:
            return outset()
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleTop.DOTTED:
            return dotted()
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleTop.DASHED:
            return dashed()
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleTop.SOLID:
            return solid()
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleTop.DOUBLE:
            return double()
