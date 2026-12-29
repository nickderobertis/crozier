

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AnalyzerDatasetKind(enum.StrEnum):
    PA_INPUT = "pa_input"
    PA_OUTPUT = "pa_output"
    PAIRED = "paired"
    UPLOAD = "upload"

    def visit(
        self,
        pa_input: typing.Callable[[], T_Result],
        pa_output: typing.Callable[[], T_Result],
        paired: typing.Callable[[], T_Result],
        upload: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AnalyzerDatasetKind.PA_INPUT:
            return pa_input()
        if self is AnalyzerDatasetKind.PA_OUTPUT:
            return pa_output()
        if self is AnalyzerDatasetKind.PAIRED:
            return paired()
        if self is AnalyzerDatasetKind.UPLOAD:
            return upload()
