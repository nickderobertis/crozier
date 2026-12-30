

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SignalAnalysisSchemaVersion(enum.StrEnum):
    SIGNAL_ANALYSIS_V1 = "signal-analysis-v1"

    def visit(self, signal_analysis_v1: typing.Callable[[], T_Result]) -> T_Result:
        if self is SignalAnalysisSchemaVersion.SIGNAL_ANALYSIS_V1:
            return signal_analysis_v1()
