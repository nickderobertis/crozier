

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeneratorConfigVersion(enum.StrEnum):
    SIGNAL_GENERATOR_V1 = "signal-generator-v1"

    def visit(self, signal_generator_v1: typing.Callable[[], T_Result]) -> T_Result:
        if self is GeneratorConfigVersion.SIGNAL_GENERATOR_V1:
            return signal_generator_v1()
