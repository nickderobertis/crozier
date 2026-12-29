

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AlignmentDiagnosticStage(enum.StrEnum):
    RAW_START = "raw_start"
    INTEGER_ALIGNED = "integer_aligned"
    FRACTIONAL_ALIGNED = "fractional_aligned"

    def visit(
        self,
        raw_start: typing.Callable[[], T_Result],
        integer_aligned: typing.Callable[[], T_Result],
        fractional_aligned: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AlignmentDiagnosticStage.RAW_START:
            return raw_start()
        if self is AlignmentDiagnosticStage.INTEGER_ALIGNED:
            return integer_aligned()
        if self is AlignmentDiagnosticStage.FRACTIONAL_ALIGNED:
            return fractional_aligned()
