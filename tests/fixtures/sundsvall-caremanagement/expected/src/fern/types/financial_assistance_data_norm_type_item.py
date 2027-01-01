

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FinancialAssistanceDataNormTypeItem(enum.StrEnum):
    """
    The norm types used for the calculation
    """

    NATIONAL_NORM = "NATIONAL_NORM"
    OTHER_NORM = "OTHER_NORM"

    def visit(
        self, national_norm: typing.Callable[[], T_Result], other_norm: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is FinancialAssistanceDataNormTypeItem.NATIONAL_NORM:
            return national_norm()
        if self is FinancialAssistanceDataNormTypeItem.OTHER_NORM:
            return other_norm()
