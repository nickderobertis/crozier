

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AnalyzerConfigSampleFormat(enum.StrEnum):
    AUTO = "auto"
    REAL = "real"
    COMPLEX = "complex"
    IQ = "iq"

    def visit(
        self,
        auto: typing.Callable[[], T_Result],
        real: typing.Callable[[], T_Result],
        complex_: typing.Callable[[], T_Result],
        iq: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AnalyzerConfigSampleFormat.AUTO:
            return auto()
        if self is AnalyzerConfigSampleFormat.REAL:
            return real()
        if self is AnalyzerConfigSampleFormat.COMPLEX:
            return complex_()
        if self is AnalyzerConfigSampleFormat.IQ:
            return iq()
