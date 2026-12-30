

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateLegRequestCodecsItem(enum.StrEnum):
    PCMU = "PCMU"
    PCMA = "PCMA"
    G722 = "G722"
    OPUS = "opus"
    AMR_WB = "AMR-WB"
    AMR_NB = "AMR-NB"

    def visit(
        self,
        pcmu: typing.Callable[[], T_Result],
        pcma: typing.Callable[[], T_Result],
        g722: typing.Callable[[], T_Result],
        opus: typing.Callable[[], T_Result],
        amr_wb: typing.Callable[[], T_Result],
        amr_nb: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CreateLegRequestCodecsItem.PCMU:
            return pcmu()
        if self is CreateLegRequestCodecsItem.PCMA:
            return pcma()
        if self is CreateLegRequestCodecsItem.G722:
            return g722()
        if self is CreateLegRequestCodecsItem.OPUS:
            return opus()
        if self is CreateLegRequestCodecsItem.AMR_WB:
            return amr_wb()
        if self is CreateLegRequestCodecsItem.AMR_NB:
            return amr_nb()
