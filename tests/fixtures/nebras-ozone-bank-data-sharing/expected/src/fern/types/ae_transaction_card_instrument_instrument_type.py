

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeTransactionCardInstrumentInstrumentType(enum.StrEnum):
    """
    The card instrument type.
    """

    APPLE_PAY = "ApplePay"
    CONTACTLESS = "Contactless"
    MAG_STRIPE = "MagStripe"
    CHIP = "Chip"
    OTHER = "Other"

    def visit(
        self,
        apple_pay: typing.Callable[[], T_Result],
        contactless: typing.Callable[[], T_Result],
        mag_stripe: typing.Callable[[], T_Result],
        chip: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeTransactionCardInstrumentInstrumentType.APPLE_PAY:
            return apple_pay()
        if self is AeTransactionCardInstrumentInstrumentType.CONTACTLESS:
            return contactless()
        if self is AeTransactionCardInstrumentInstrumentType.MAG_STRIPE:
            return mag_stripe()
        if self is AeTransactionCardInstrumentInstrumentType.CHIP:
            return chip()
        if self is AeTransactionCardInstrumentInstrumentType.OTHER:
            return other()
