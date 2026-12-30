

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .money import Money
from .offer_history_list import OfferHistoryList
from .offer_type import OfferType


class Offer(UniversalBaseModel):
    """
    The merchant-proposed offer for a dispute.
    """

    buyer_requested_amount: typing.Optional[Money] = pydantic.Field(default=None)
    """
    The customer-requested refund for this dispute.
    """

    seller_offered_amount: typing.Optional[Money] = pydantic.Field(default=None)
    """
    The merchant-offered refund for this dispute.
    """

    offer_type: typing.Optional[OfferType] = None
    history: typing.Optional[OfferHistoryList] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
