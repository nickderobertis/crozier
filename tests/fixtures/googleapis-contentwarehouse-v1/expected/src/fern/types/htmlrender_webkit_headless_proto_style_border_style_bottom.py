

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HtmlrenderWebkitHeadlessProtoStyleBorderStyleBottom(enum.StrEnum):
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
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleBottom.BNONE:
            return bnone()
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleBottom.BHIDDEN:
            return bhidden()
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleBottom.INSET:
            return inset()
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleBottom.GROOVE:
            return groove()
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleBottom.RIDGE:
            return ridge()
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleBottom.OUTSET:
            return outset()
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleBottom.DOTTED:
            return dotted()
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleBottom.DASHED:
            return dashed()
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleBottom.SOLID:
            return solid()
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleBottom.DOUBLE:
            return double()
