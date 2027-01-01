

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FinancialAssistanceDataMaritalStatus(enum.StrEnum):
    """
    Marital status of the applicant
    """

    SINGLE = "SINGLE"
    COHABITING = "COHABITING"

    def visit(self, single: typing.Callable[[], T_Result], cohabiting: typing.Callable[[], T_Result]) -> T_Result:
        if self is FinancialAssistanceDataMaritalStatus.SINGLE:
            return single()
        if self is FinancialAssistanceDataMaritalStatus.COHABITING:
            return cohabiting()
