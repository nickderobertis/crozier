

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IconTheme(enum.StrEnum):
    """
    Optional specifier for the theme this icon is designed for. 'light' indicates the icon is designed to be used with a light background, and 'dark' indicates the icon is designed to be used with a dark background. If not provided, the client should assume the icon can be used with any theme.
    """

    LIGHT = "light"
    DARK = "dark"

    def visit(self, light: typing.Callable[[], T_Result], dark: typing.Callable[[], T_Result]) -> T_Result:
        if self is IconTheme.LIGHT:
            return light()
        if self is IconTheme.DARK:
            return dark()
