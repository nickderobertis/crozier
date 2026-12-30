

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BackgroundColoredTextBackgroundColor(enum.StrEnum):
    """
    [Optional] Color of the background. The text color can change depending on the selected background color, and the client does not have control over this. If missing, the background will be WHITE.
    """

    UNKNOWN_COLOR = "UNKNOWN_COLOR"
    WHITE = "WHITE"
    YELLOW = "YELLOW"
    ORANGE = "ORANGE"
    GREEN = "GREEN"
    BLUE = "BLUE"
    GREY = "GREY"

    def visit(
        self,
        unknown_color: typing.Callable[[], T_Result],
        white: typing.Callable[[], T_Result],
        yellow: typing.Callable[[], T_Result],
        orange: typing.Callable[[], T_Result],
        green: typing.Callable[[], T_Result],
        blue: typing.Callable[[], T_Result],
        grey: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BackgroundColoredTextBackgroundColor.UNKNOWN_COLOR:
            return unknown_color()
        if self is BackgroundColoredTextBackgroundColor.WHITE:
            return white()
        if self is BackgroundColoredTextBackgroundColor.YELLOW:
            return yellow()
        if self is BackgroundColoredTextBackgroundColor.ORANGE:
            return orange()
        if self is BackgroundColoredTextBackgroundColor.GREEN:
            return green()
        if self is BackgroundColoredTextBackgroundColor.BLUE:
            return blue()
        if self is BackgroundColoredTextBackgroundColor.GREY:
            return grey()
