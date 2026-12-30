

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HtmlrenderWebkitHeadlessProtoStyleVisibility(enum.StrEnum):
    VISIBLE = "VISIBLE"
    HIDDEN = "HIDDEN"
    COLLAPSE = "COLLAPSE"

    def visit(
        self,
        visible: typing.Callable[[], T_Result],
        hidden: typing.Callable[[], T_Result],
        collapse: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HtmlrenderWebkitHeadlessProtoStyleVisibility.VISIBLE:
            return visible()
        if self is HtmlrenderWebkitHeadlessProtoStyleVisibility.HIDDEN:
            return hidden()
        if self is HtmlrenderWebkitHeadlessProtoStyleVisibility.COLLAPSE:
            return collapse()
