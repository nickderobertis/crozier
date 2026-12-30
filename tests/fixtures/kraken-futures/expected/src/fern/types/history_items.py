

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .history_items_type import HistoryItemsType


class HistoryItems(UniversalBaseModel):
    price: typing.Optional[float] = pydantic.Field(default=None)
    """
    For futures: The price of a fill. For indices: The calculated value.
    """

    side: typing.Optional[str] = pydantic.Field(default=None)
    """
    The classification of the taker side in the matched trade: 'buy' if the taker is a buyer, 'sell' if the taker is a seller.
    """

    size: typing.Optional[str] = pydantic.Field(default=None)
    """
    For futures: The size of a fill. For indices: Not returned because N/A.
    """

    time: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date and time of a trade or index computation.
    """

    trade_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    For futures: A continuous index starting at 1 for the first fill in a Futures contract maturity. For indices: Not returned because N/A.
    """

    type: typing.Optional[HistoryItemsType] = pydantic.Field(default=None)
    """
    The classification of the matched trade in an orderbook.
    """

    uid: typing.Optional[str] = None
    instrument_identification_type: typing.Optional[str] = None
    isin: typing.Optional[str] = None
    execution_venue: typing.Optional[str] = None
    price_notation: typing.Optional[str] = None
    price_currency: typing.Optional[str] = None
    notional_amount: typing.Optional[float] = None
    notional_currency: typing.Optional[str] = None
    publication_time: typing.Optional[str] = None
    publication_venue: typing.Optional[str] = None
    transaction_identification_code: typing.Optional[str] = None
    to_be_cleared: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
