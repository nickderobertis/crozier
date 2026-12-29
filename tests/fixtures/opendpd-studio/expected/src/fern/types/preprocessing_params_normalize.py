

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PreprocessingParamsNormalize(enum.StrEnum):
    NONE = "none"
    PEAK_INPUT = "peak_input"

    def visit(self, none: typing.Callable[[], T_Result], peak_input: typing.Callable[[], T_Result]) -> T_Result:
        if self is PreprocessingParamsNormalize.NONE:
            return none()
        if self is PreprocessingParamsNormalize.PEAK_INPUT:
            return peak_input()
