

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HtmlrenderWebkitHeadlessProtoStyleBorderStyleRight(enum.StrEnum):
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
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleRight.BNONE:
            return bnone()
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleRight.BHIDDEN:
            return bhidden()
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleRight.INSET:
            return inset()
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleRight.GROOVE:
            return groove()
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleRight.RIDGE:
            return ridge()
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleRight.OUTSET:
            return outset()
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleRight.DOTTED:
            return dotted()
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleRight.DASHED:
            return dashed()
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleRight.SOLID:
            return solid()
        if self is HtmlrenderWebkitHeadlessProtoStyleBorderStyleRight.DOUBLE:
            return double()
