

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeneratedSignalKind(enum.StrEnum):
    PA_INPUT = "pa_input"

    def visit(self, pa_input: typing.Callable[[], T_Result]) -> T_Result:
        if self is GeneratedSignalKind.PA_INPUT:
            return pa_input()
