

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HtmlrenderWebkitHeadlessProtoStyleBorderStyleLeft(enum.StrEnum):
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
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleLeft.BNONE:
            return bnone()
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleLeft.BHIDDEN:
            return bhidden()
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleLeft.INSET:
            return inset()
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleLeft.GROOVE:
            return groove()
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleLeft.RIDGE:
            return ridge()
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleLeft.OUTSET:
            return outset()
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleLeft.DOTTED:
            return dotted()
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleLeft.DASHED:
            return dashed()
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleLeft.SOLID:
            return solid()
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleLeft.DOUBLE:
            return double()
