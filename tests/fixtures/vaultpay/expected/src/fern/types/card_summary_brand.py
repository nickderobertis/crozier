

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CardSummaryBrand(enum.StrEnum):
    VISA = "visa"
    MASTERCARD = "mastercard"
    AMEX = "amex"
    DISCOVER = "discover"

    def visit(
        self,
        visa: typing.Callable[[], T_Result],
        mastercard: typing.Callable[[], T_Result],
        amex: typing.Callable[[], T_Result],
        discover: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CardSummaryBrand.VISA:
            return visa()
        if self is CardSummaryBrand.MASTERCARD:
            return mastercard()
        if self is CardSummaryBrand.AMEX:
            return amex()
        if self is CardSummaryBrand.DISCOVER:
            return discover()
