

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BatchOrderSendTrailingStopDeviationUnit(enum.StrEnum):
    """
    Defines how the trailing trigger price is calculated from the requested trigger signal.
    """

    PERCENT = "PERCENT"
    QUOTE_CURRENCY = "QUOTE_CURRENCY"

    def visit(self, percent: typing.Callable[[], T_Result], quote_currency: typing.Callable[[], T_Result]) -> T_Result:
        if self is BatchOrderSendTrailingStopDeviationUnit.PERCENT:
            return percent()
        if self is BatchOrderSendTrailingStopDeviationUnit.QUOTE_CURRENCY:
            return quote_currency()
