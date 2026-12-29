

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .order_book_data_ask import OrderBookDataAsk
from .order_book_data_bid import OrderBookDataBid


class OrderBookData(UniversalBaseModel):
    bid: typing.Optional[OrderBookDataBid] = None
    ask: typing.Optional[OrderBookDataAsk] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
