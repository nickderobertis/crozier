

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AnalyzerConfigWindow(enum.StrEnum):
    HANN = "hann"
    HAMMING = "hamming"
    BLACKMAN = "blackman"
    BOXCAR = "boxcar"

    def visit(
        self,
        hann: typing.Callable[[], T_Result],
        hamming: typing.Callable[[], T_Result],
        blackman: typing.Callable[[], T_Result],
        boxcar: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AnalyzerConfigWindow.HANN:
            return hann()
        if self is AnalyzerConfigWindow.HAMMING:
            return hamming()
        if self is AnalyzerConfigWindow.BLACKMAN:
            return blackman()
        if self is AnalyzerConfigWindow.BOXCAR:
            return boxcar()
