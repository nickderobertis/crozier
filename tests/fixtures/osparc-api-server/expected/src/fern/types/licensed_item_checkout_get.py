

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .user_id_int import UserIdInt
from .wallet_id_int import WalletIdInt


class LicensedItemCheckoutGet(UniversalBaseModel):
    licensed_item_checkout_id: str
    licensed_item_id: str
    key: str
    version: str
    wallet_id: WalletIdInt
    user_id: UserIdInt
    product_name: str
    started_at: dt.datetime
    stopped_at: typing.Optional[dt.datetime] = None
    num_of_seats: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
