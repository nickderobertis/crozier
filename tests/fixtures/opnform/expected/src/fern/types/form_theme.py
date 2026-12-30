

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FormTheme(enum.StrEnum):
    DEFAULT = "default"
    SIMPLE = "simple"
    NOTION = "notion"

    def visit(
        self,
        default: typing.Callable[[], T_Result],
        simple: typing.Callable[[], T_Result],
        notion: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FormTheme.DEFAULT:
            return default()
        if self is FormTheme.SIMPLE:
            return simple()
        if self is FormTheme.NOTION:
            return notion()
