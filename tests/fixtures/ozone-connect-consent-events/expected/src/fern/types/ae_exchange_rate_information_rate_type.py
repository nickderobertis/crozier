

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeExchangeRateInformationRateType(enum.StrEnum):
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
        if self is AeExchangeRateInformationRateType.ACTUAL:
            return actual()
        if self is AeExchangeRateInformationRateType.AGREED:
            return agreed()
        if self is AeExchangeRateInformationRateType.INDICATIVE:
            return indicative()
