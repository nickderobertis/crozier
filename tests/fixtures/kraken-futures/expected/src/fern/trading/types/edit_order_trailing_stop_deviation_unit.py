

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class EditOrderTrailingStopDeviationUnit(enum.StrEnum):
    """
    Defines how the trailing trigger price is calculated from the requested trigger signal. Relevant only for trailing stop orders.
    """

    PERCENT = "PERCENT"
    QUOTE_CURRENCY = "QUOTE_CURRENCY"

    def visit(self, percent: typing.Callable[[], T_Result], quote_currency: typing.Callable[[], T_Result]) -> T_Result:
        if self is EditOrderTrailingStopDeviationUnit.PERCENT:
            return percent()
        if self is EditOrderTrailingStopDeviationUnit.QUOTE_CURRENCY:
            return quote_currency()
