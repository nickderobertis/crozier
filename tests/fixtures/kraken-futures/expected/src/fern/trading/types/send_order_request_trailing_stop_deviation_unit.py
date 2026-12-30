

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class SendOrderRequestTrailingStopDeviationUnit(enum.StrEnum):
    """
    Defines how the trailing trigger price is calculated from the requested trigger signal. Required if order type is trailing_stop.
    """

    PERCENT = "PERCENT"
    QUOTE_CURRENCY = "QUOTE_CURRENCY"

    def visit(self, percent: typing.Callable[[], T_Result], quote_currency: typing.Callable[[], T_Result]) -> T_Result:
        if self is SendOrderRequestTrailingStopDeviationUnit.PERCENT:
            return percent()
        if self is SendOrderRequestTrailingStopDeviationUnit.QUOTE_CURRENCY:
            return quote_currency()
