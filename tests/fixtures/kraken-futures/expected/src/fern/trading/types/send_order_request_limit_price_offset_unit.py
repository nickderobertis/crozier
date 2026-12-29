

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class SendOrderRequestLimitPriceOffsetUnit(enum.StrEnum):
    """
    Defines the unit for the relative limit price distance from the trigger's stopPrice. Must be set together with limitPriceOffsetValue.
    """

    QUOTE_CURRENCY = "QUOTE_CURRENCY"
    PERCENT = "PERCENT"

    def visit(self, quote_currency: typing.Callable[[], T_Result], percent: typing.Callable[[], T_Result]) -> T_Result:
        if self is SendOrderRequestLimitPriceOffsetUnit.QUOTE_CURRENCY:
            return quote_currency()
        if self is SendOrderRequestLimitPriceOffsetUnit.PERCENT:
            return percent()
