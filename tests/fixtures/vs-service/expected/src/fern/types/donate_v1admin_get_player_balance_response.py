

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .donate_v1admin_get_player_balance_response_coins import DonateV1AdminGetPlayerBalanceResponseCoins


class DonateV1AdminGetPlayerBalanceResponse(UniversalBaseModel):
    player_id: typing.Optional[str] = None
    player_name: typing.Optional[str] = None
    coins: typing.Optional[DonateV1AdminGetPlayerBalanceResponseCoins] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
