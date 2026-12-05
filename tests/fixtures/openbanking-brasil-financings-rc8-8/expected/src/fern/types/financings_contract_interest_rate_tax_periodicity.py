

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FinancingsContractInterestRateTaxPeriodicity(enum.StrEnum):
    """
    "Periodicidade da taxa . (Vide  Enum)
    a.m - ao mês
    a.a. - ao ano"
    """

    AM = "AM"
    AA = "AA"

    def visit(self, am: typing.Callable[[], T_Result], aa: typing.Callable[[], T_Result]) -> T_Result:
        if self is FinancingsContractInterestRateTaxPeriodicity.AM:
            return am()
        if self is FinancingsContractInterestRateTaxPeriodicity.AA:
            return aa()
