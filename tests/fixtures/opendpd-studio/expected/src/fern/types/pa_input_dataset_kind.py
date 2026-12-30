

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PaInputDatasetKind(enum.StrEnum):
    PA_INPUT = "pa_input"

    def visit(self, pa_input: typing.Callable[[], T_Result]) -> T_Result:
        if self is PaInputDatasetKind.PA_INPUT:
            return pa_input()
