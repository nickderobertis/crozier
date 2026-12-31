

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DocumentForm(enum.StrEnum):
    ELECTRONIC = "electronic"
    PAPER = "paper"

    def visit(self, electronic: typing.Callable[[], T_Result], paper: typing.Callable[[], T_Result]) -> T_Result:
        if self is DocumentForm.ELECTRONIC:
            return electronic()
        if self is DocumentForm.PAPER:
            return paper()
