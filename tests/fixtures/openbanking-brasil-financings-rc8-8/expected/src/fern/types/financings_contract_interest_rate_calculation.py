

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FinancingsContractInterestRateCalculation(enum.StrEnum):
    """
    Base de cálculo
    """

    TWENTY_ONE252 = "21/252"
    THIRTY360 = "30/360"
    THIRTY365 = "30/365"

    def visit(
        self,
        twenty_one252: typing.Callable[[], T_Result],
        thirty360: typing.Callable[[], T_Result],
        thirty365: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FinancingsContractInterestRateCalculation.TWENTY_ONE252:
            return twenty_one252()
        if self is FinancingsContractInterestRateCalculation.THIRTY360:
            return thirty360()
        if self is FinancingsContractInterestRateCalculation.THIRTY365:
            return thirty365()
