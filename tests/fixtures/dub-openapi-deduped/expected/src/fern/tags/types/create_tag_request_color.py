

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateTagRequestColor(enum.StrEnum):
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
        if self is CreateTagRequestColor.RED:
            return red()
        if self is CreateTagRequestColor.YELLOW:
            return yellow()
        if self is CreateTagRequestColor.GREEN:
            return green()
        if self is CreateTagRequestColor.BLUE:
            return blue()
        if self is CreateTagRequestColor.PURPLE:
            return purple()
        if self is CreateTagRequestColor.PINK:
            return pink()
        if self is CreateTagRequestColor.BROWN:
            return brown()
