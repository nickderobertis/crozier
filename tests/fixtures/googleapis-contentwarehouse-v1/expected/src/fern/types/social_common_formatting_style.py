

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialCommonFormattingStyle(enum.StrEnum):
    """
    If set, this indicates that the segment should be rendered with the specified style. The absence of an explicit style represents "no style", i.e. the segment can be rendered with the default style chosen by the application.
    """

    UNKNOWN_STYLE = "UNKNOWN_STYLE"
    HEADING1 = "HEADING_1"
    HEADING2 = "HEADING_2"
    HEADING3 = "HEADING_3"
    HEADING4 = "HEADING_4"

    def visit(
        self,
        unknown_style: typing.Callable[[], T_Result],
        heading1: typing.Callable[[], T_Result],
        heading2: typing.Callable[[], T_Result],
        heading3: typing.Callable[[], T_Result],
        heading4: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SocialCommonFormattingStyle.UNKNOWN_STYLE:
            return unknown_style()
        if self is SocialCommonFormattingStyle.HEADING1:
            return heading1()
        if self is SocialCommonFormattingStyle.HEADING2:
            return heading2()
        if self is SocialCommonFormattingStyle.HEADING3:
            return heading3()
        if self is SocialCommonFormattingStyle.HEADING4:
            return heading4()
