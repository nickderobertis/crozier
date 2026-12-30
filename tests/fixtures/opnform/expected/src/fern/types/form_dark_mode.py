

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FormDarkMode(enum.StrEnum):
    LIGHT = "light"
    DARK = "dark"
    AUTO = "auto"

    def visit(
        self,
        light: typing.Callable[[], T_Result],
        dark: typing.Callable[[], T_Result],
        auto: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FormDarkMode.LIGHT:
            return light()
        if self is FormDarkMode.DARK:
            return dark()
        if self is FormDarkMode.AUTO:
            return auto()
