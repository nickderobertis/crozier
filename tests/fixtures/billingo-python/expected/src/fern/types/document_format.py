

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DocumentFormat(enum.StrEnum):
    EMPTY = ""
    ELECTRONIC = "electronic"
    TRADITIONAL = "traditional"

    def visit(
        self,
        empty: typing.Callable[[], T_Result],
        electronic: typing.Callable[[], T_Result],
        traditional: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DocumentFormat.EMPTY:
            return empty()
        if self is DocumentFormat.ELECTRONIC:
            return electronic()
        if self is DocumentFormat.TRADITIONAL:
            return traditional()
