

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TagSchemaColor(enum.StrEnum):
    """
    The color of the tag.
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
        if self is TagSchemaColor.RED:
            return red()
        if self is TagSchemaColor.YELLOW:
            return yellow()
        if self is TagSchemaColor.GREEN:
            return green()
        if self is TagSchemaColor.BLUE:
            return blue()
        if self is TagSchemaColor.PURPLE:
            return purple()
        if self is TagSchemaColor.PINK:
            return pink()
        if self is TagSchemaColor.BROWN:
            return brown()
