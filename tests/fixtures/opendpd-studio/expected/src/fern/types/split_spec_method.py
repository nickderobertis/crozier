

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SplitSpecMethod(enum.StrEnum):
    CONTIGUOUS = "contiguous"

    def visit(self, contiguous: typing.Callable[[], T_Result]) -> T_Result:
        if self is SplitSpecMethod.CONTIGUOUS:
            return contiguous()
