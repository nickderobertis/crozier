

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BaselineScoreKind(enum.StrEnum):
    SURROGATE_WITHOUT_DPD = "surrogate_without_dpd"
    MEASURED_WITHOUT_DPD = "measured_without_dpd"
    ILC_IDEAL = "ilc_ideal"

    def visit(
        self,
        surrogate_without_dpd: typing.Callable[[], T_Result],
        measured_without_dpd: typing.Callable[[], T_Result],
        ilc_ideal: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BaselineScoreKind.SURROGATE_WITHOUT_DPD:
            return surrogate_without_dpd()
        if self is BaselineScoreKind.MEASURED_WITHOUT_DPD:
            return measured_without_dpd()
        if self is BaselineScoreKind.ILC_IDEAL:
            return ilc_ideal()
