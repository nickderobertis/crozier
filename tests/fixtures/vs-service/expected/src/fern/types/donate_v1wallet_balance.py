

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .donate_v1wallet_balance_coins import DonateV1WalletBalanceCoins


class DonateV1WalletBalance(UniversalBaseModel):
    player_id: typing.Optional[str] = None
    player_name: typing.Optional[str] = None
    coins: typing.Optional[DonateV1WalletBalanceCoins] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
