

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingModelsMediaPaidOfferDetailPaidOfferType(enum.StrEnum):
    """
    Specifies the type of offer.
    """

    UNKNOWN_PAID_OFFER_TYPE = "UNKNOWN_PAID_OFFER_TYPE"
    RENT = "RENT"
    BUY = "BUY"

    def visit(
        self,
        unknown_paid_offer_type: typing.Callable[[], T_Result],
        rent: typing.Callable[[], T_Result],
        buy: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingModelsMediaPaidOfferDetailPaidOfferType.UNKNOWN_PAID_OFFER_TYPE:
            return unknown_paid_offer_type()
        if self is NlpSemanticParsingModelsMediaPaidOfferDetailPaidOfferType.RENT:
            return rent()
        if self is NlpSemanticParsingModelsMediaPaidOfferDetailPaidOfferType.BUY:
            return buy()
