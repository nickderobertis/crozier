

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SyntheticSuiteGenerator(enum.StrEnum):
    SYNTHETIC_MEMORY_PA_V1 = "synthetic-memory-pa-v1"

    def visit(self, synthetic_memory_pa_v1: typing.Callable[[], T_Result]) -> T_Result:
        if self is SyntheticSuiteGenerator.SYNTHETIC_MEMORY_PA_V1:
            return synthetic_memory_pa_v1()
