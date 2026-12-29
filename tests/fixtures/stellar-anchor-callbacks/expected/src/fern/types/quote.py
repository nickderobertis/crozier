

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .stellar_id import StellarId


class Quote(UniversalBaseModel):
    id: typing.Optional[str] = None
    sell_amount: typing.Optional[str] = None
    sell_asset: typing.Optional[str] = None
    buy_amount: typing.Optional[str] = None
    buy_asset: typing.Optional[str] = None
    expires_at: typing.Optional[dt.datetime] = None
    price: typing.Optional[str] = None
    total_price: typing.Optional[str] = None
    creator: typing.Optional[StellarId] = None
    transaction_id: typing.Optional[str] = None
    created_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
