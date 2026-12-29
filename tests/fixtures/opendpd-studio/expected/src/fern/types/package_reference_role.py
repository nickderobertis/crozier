

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PackageReferenceRole(enum.StrEnum):
    PA_SURROGATE = "pa_surrogate"
    DPD_MODEL = "dpd_model"
    INITIAL_WEIGHTS = "initial_weights"
    QAT_FLOAT_PRETRAINING = "qat_float_pretraining"

    def visit(
        self,
        pa_surrogate: typing.Callable[[], T_Result],
        dpd_model: typing.Callable[[], T_Result],
        initial_weights: typing.Callable[[], T_Result],
        qat_float_pretraining: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PackageReferenceRole.PA_SURROGATE:
            return pa_surrogate()
        if self is PackageReferenceRole.DPD_MODEL:
            return dpd_model()
        if self is PackageReferenceRole.INITIAL_WEIGHTS:
            return initial_weights()
        if self is PackageReferenceRole.QAT_FLOAT_PRETRAINING:
            return qat_float_pretraining()
