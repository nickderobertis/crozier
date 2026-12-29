

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeneratorConfigLengthMode(enum.StrEnum):
    SAMPLES = "samples"
    DURATION = "duration"

    def visit(self, samples: typing.Callable[[], T_Result], duration: typing.Callable[[], T_Result]) -> T_Result:
        if self is GeneratorConfigLengthMode.SAMPLES:
            return samples()
        if self is GeneratorConfigLengthMode.DURATION:
            return duration()
