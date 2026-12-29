

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ModelEvidenceTrainingPath(enum.StrEnum):
    GRADIENT = "gradient"
    GRADIENT_DLA = "gradient_dla"
    LEAST_SQUARES = "least_squares"
    ILA_LEAST_SQUARES = "ila_least_squares"
    ILC_ILA = "ilc_ila"

    def visit(
        self,
        gradient: typing.Callable[[], T_Result],
        gradient_dla: typing.Callable[[], T_Result],
        least_squares: typing.Callable[[], T_Result],
        ila_least_squares: typing.Callable[[], T_Result],
        ilc_ila: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ModelEvidenceTrainingPath.GRADIENT:
            return gradient()
        if self is ModelEvidenceTrainingPath.GRADIENT_DLA:
            return gradient_dla()
        if self is ModelEvidenceTrainingPath.LEAST_SQUARES:
            return least_squares()
        if self is ModelEvidenceTrainingPath.ILA_LEAST_SQUARES:
            return ila_least_squares()
        if self is ModelEvidenceTrainingPath.ILC_ILA:
            return ilc_ila()
