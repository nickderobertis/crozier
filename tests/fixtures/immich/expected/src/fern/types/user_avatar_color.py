

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UserAvatarColor(enum.StrEnum):
    """
    User avatar color
    """

    PRIMARY = "primary"
    PINK = "pink"
    RED = "red"
    YELLOW = "yellow"
    BLUE = "blue"
    GREEN = "green"
    PURPLE = "purple"
    ORANGE = "orange"
    GRAY = "gray"
    AMBER = "amber"

    def visit(
        self,
        primary: typing.Callable[[], T_Result],
        pink: typing.Callable[[], T_Result],
        red: typing.Callable[[], T_Result],
        yellow: typing.Callable[[], T_Result],
        blue: typing.Callable[[], T_Result],
        green: typing.Callable[[], T_Result],
        purple: typing.Callable[[], T_Result],
        orange: typing.Callable[[], T_Result],
        gray: typing.Callable[[], T_Result],
        amber: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UserAvatarColor.PRIMARY:
            return primary()
        if self is UserAvatarColor.PINK:
            return pink()
        if self is UserAvatarColor.RED:
            return red()
        if self is UserAvatarColor.YELLOW:
            return yellow()
        if self is UserAvatarColor.BLUE:
            return blue()
        if self is UserAvatarColor.GREEN:
            return green()
        if self is UserAvatarColor.PURPLE:
            return purple()
        if self is UserAvatarColor.ORANGE:
            return orange()
        if self is UserAvatarColor.GRAY:
            return gray()
        if self is UserAvatarColor.AMBER:
            return amber()
