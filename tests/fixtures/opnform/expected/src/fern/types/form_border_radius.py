

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FormBorderRadius(enum.StrEnum):
    NONE = "none"
    SMALL = "small"
    FULL = "full"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        small: typing.Callable[[], T_Result],
        full: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FormBorderRadius.NONE:
            return none()
        if self is FormBorderRadius.SMALL:
            return small()
        if self is FormBorderRadius.FULL:
            return full()
