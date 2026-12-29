

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SignalDatasetKind(enum.StrEnum):
    PA_INPUT = "pa_input"
    PA_OUTPUT = "pa_output"

    def visit(self, pa_input: typing.Callable[[], T_Result], pa_output: typing.Callable[[], T_Result]) -> T_Result:
        if self is SignalDatasetKind.PA_INPUT:
            return pa_input()
        if self is SignalDatasetKind.PA_OUTPUT:
            return pa_output()
