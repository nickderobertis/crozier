

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SignalReferenceKind(enum.StrEnum):
    LINEAR_GAIN_TARGET = "linear_gain_target"
    MEASURED_PA_OUTPUT = "measured_pa_output"
    PA_SURROGATE_OUTPUT = "pa_surrogate_output"

    def visit(
        self,
        linear_gain_target: typing.Callable[[], T_Result],
        measured_pa_output: typing.Callable[[], T_Result],
        pa_surrogate_output: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SignalReferenceKind.LINEAR_GAIN_TARGET:
            return linear_gain_target()
        if self is SignalReferenceKind.MEASURED_PA_OUTPUT:
            return measured_pa_output()
        if self is SignalReferenceKind.PA_SURROGATE_OUTPUT:
            return pa_surrogate_output()
