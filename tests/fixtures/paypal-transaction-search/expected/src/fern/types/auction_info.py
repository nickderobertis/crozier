

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .date_time import DateTime


class AuctionInfo(UniversalBaseModel):
    """
    The auction information.
    """

    auction_site: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the auction site.
    """

    auction_item_site: typing.Optional[str] = pydantic.Field(default=None)
    """
    The auction site URL.
    """

    auction_buyer_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of the buyer who makes the purchase in the auction. This ID might be different from the payer ID provided for the payment.
    """

    auction_closing_date: typing.Optional[DateTime] = pydantic.Field(default=None)
    """
    The date and time when the auction closes, in [Internet date and time format](https://tools.ietf.org/html/rfc3339#section-5.6).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
