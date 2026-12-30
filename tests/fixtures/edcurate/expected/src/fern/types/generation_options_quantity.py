

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GenerationOptionsQuantity(enum.StrEnum):
    FEWER = "fewer"
    STANDARD = "standard"

    def visit(self, fewer: typing.Callable[[], T_Result], standard: typing.Callable[[], T_Result]) -> T_Result:
        if self is GenerationOptionsQuantity.FEWER:
            return fewer()
        if self is GenerationOptionsQuantity.STANDARD:
            return standard()
