

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EvidenceType(enum.StrEnum):
    """
    What kind of evidence a result represents. Never inferred, always declared.
    """

    PA_MODELING = "pa_modeling"
    DPD_SURROGATE = "dpd_surrogate"
    DPD_MEASURED = "dpd_measured"

    def visit(
        self,
        pa_modeling: typing.Callable[[], T_Result],
        dpd_surrogate: typing.Callable[[], T_Result],
        dpd_measured: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EvidenceType.PA_MODELING:
            return pa_modeling()
        if self is EvidenceType.DPD_SURROGATE:
            return dpd_surrogate()
        if self is EvidenceType.DPD_MEASURED:
            return dpd_measured()
