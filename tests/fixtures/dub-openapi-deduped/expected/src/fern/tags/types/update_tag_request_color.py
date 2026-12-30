

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UpdateTagRequestColor(enum.StrEnum):
    """
    The color of the tag. If not provided, a random color will be used from the list: red, yellow, green, blue, purple, pink, brown.
    """

    RED = "red"
    YELLOW = "yellow"
    GREEN = "green"
    BLUE = "blue"
    PURPLE = "purple"
    PINK = "pink"
    BROWN = "brown"

    def visit(
        self,
        red: typing.Callable[[], T_Result],
        yellow: typing.Callable[[], T_Result],
        green: typing.Callable[[], T_Result],
        blue: typing.Callable[[], T_Result],
        purple: typing.Callable[[], T_Result],
        pink: typing.Callable[[], T_Result],
        brown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UpdateTagRequestColor.RED:
            return red()
        if self is UpdateTagRequestColor.YELLOW:
            return yellow()
        if self is UpdateTagRequestColor.GREEN:
            return green()
        if self is UpdateTagRequestColor.BLUE:
            return blue()
        if self is UpdateTagRequestColor.PURPLE:
            return purple()
        if self is UpdateTagRequestColor.PINK:
            return pink()
        if self is UpdateTagRequestColor.BROWN:
            return brown()
