

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FigureSourceSignalNode(enum.StrEnum):
    DPD_INPUT = "dpd_input"
    PA_INPUT = "pa_input"
    PA_OUTPUT = "pa_output"
    UNKNOWN = "unknown"

    def visit(
        self,
        dpd_input: typing.Callable[[], T_Result],
        pa_input: typing.Callable[[], T_Result],
        pa_output: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FigureSourceSignalNode.DPD_INPUT:
            return dpd_input()
        if self is FigureSourceSignalNode.PA_INPUT:
            return pa_input()
        if self is FigureSourceSignalNode.PA_OUTPUT:
            return pa_output()
        if self is FigureSourceSignalNode.UNKNOWN:
            return unknown()
