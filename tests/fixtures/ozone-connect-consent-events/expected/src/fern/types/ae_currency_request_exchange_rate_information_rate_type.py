

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeCurrencyRequestExchangeRateInformationRateType(enum.StrEnum):
    """
    Specifies the type used to complete the currency exchange.
    """

    ACTUAL = "Actual"
    AGREED = "Agreed"
    INDICATIVE = "Indicative"

    def visit(
        self,
        actual: typing.Callable[[], T_Result],
        agreed: typing.Callable[[], T_Result],
        indicative: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeCurrencyRequestExchangeRateInformationRateType.ACTUAL:
            return actual()
        if self is AeCurrencyRequestExchangeRateInformationRateType.AGREED:
            return agreed()
        if self is AeCurrencyRequestExchangeRateInformationRateType.INDICATIVE:
            return indicative()
