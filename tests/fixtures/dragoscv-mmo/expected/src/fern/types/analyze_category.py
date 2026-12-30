

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AnalyzeCategory(enum.StrEnum):
    DSP = "dsp"
    STEMS = "stems"
    FINGERPRINT = "fingerprint"

    def visit(
        self,
        dsp: typing.Callable[[], T_Result],
        stems: typing.Callable[[], T_Result],
        fingerprint: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AnalyzeCategory.DSP:
            return dsp()
        if self is AnalyzeCategory.STEMS:
            return stems()
        if self is AnalyzeCategory.FINGERPRINT:
            return fingerprint()
