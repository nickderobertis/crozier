

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FormPropertyWidth(enum.StrEnum):
    """
    The width of the block in the form layout.
    """

    FULL = "full"
    ONE2 = "1/2"
    ONE3 = "1/3"
    TWO3 = "2/3"
    ONE4 = "1/4"
    THREE4 = "3/4"

    def visit(
        self,
        full: typing.Callable[[], T_Result],
        one2: typing.Callable[[], T_Result],
        one3: typing.Callable[[], T_Result],
        two3: typing.Callable[[], T_Result],
        one4: typing.Callable[[], T_Result],
        three4: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FormPropertyWidth.FULL:
            return full()
        if self is FormPropertyWidth.ONE2:
            return one2()
        if self is FormPropertyWidth.ONE3:
            return one3()
        if self is FormPropertyWidth.TWO3:
            return two3()
        if self is FormPropertyWidth.ONE4:
            return one4()
        if self is FormPropertyWidth.THREE4:
            return three4()
