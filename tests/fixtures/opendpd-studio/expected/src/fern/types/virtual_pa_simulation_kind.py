

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VirtualPaSimulationKind(enum.StrEnum):
    SIMULATED_PA_OUTPUT = "simulated_pa_output"

    def visit(self, simulated_pa_output: typing.Callable[[], T_Result]) -> T_Result:
        if self is VirtualPaSimulationKind.SIMULATED_PA_OUTPUT:
            return simulated_pa_output()
