

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PdfProgressPhase(enum.StrEnum):
    LOADING = "loading"
    RENDERING = "rendering"

    def visit(self, loading: typing.Callable[[], T_Result], rendering: typing.Callable[[], T_Result]) -> T_Result:
        if self is PdfProgressPhase.LOADING:
            return loading()
        if self is PdfProgressPhase.RENDERING:
            return rendering()
