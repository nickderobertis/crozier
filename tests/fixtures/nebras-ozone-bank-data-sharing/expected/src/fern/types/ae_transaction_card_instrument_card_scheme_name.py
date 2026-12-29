

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeTransactionCardInstrumentCardSchemeName(enum.StrEnum):
    """
    Name of the card scheme.
    """

    AMERICAN_EXPRESS = "AmericanExpress"
    DINERS = "Diners"
    DISCOVER = "Discover"
    GCC = "GCC"
    MASTER_CARD = "MasterCard"
    UPI = "UPI"
    VISA = "VISA"

    def visit(
        self,
        american_express: typing.Callable[[], T_Result],
        diners: typing.Callable[[], T_Result],
        discover: typing.Callable[[], T_Result],
        gcc: typing.Callable[[], T_Result],
        master_card: typing.Callable[[], T_Result],
        upi: typing.Callable[[], T_Result],
        visa: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeTransactionCardInstrumentCardSchemeName.AMERICAN_EXPRESS:
            return american_express()
        if self is AeTransactionCardInstrumentCardSchemeName.DINERS:
            return diners()
        if self is AeTransactionCardInstrumentCardSchemeName.DISCOVER:
            return discover()
        if self is AeTransactionCardInstrumentCardSchemeName.GCC:
            return gcc()
        if self is AeTransactionCardInstrumentCardSchemeName.MASTER_CARD:
            return master_card()
        if self is AeTransactionCardInstrumentCardSchemeName.UPI:
            return upi()
        if self is AeTransactionCardInstrumentCardSchemeName.VISA:
            return visa()
