

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .donate_v1get_my_balance_response_coins import DonateV1GetMyBalanceResponseCoins


class DonateV1GetMyBalanceResponse(UniversalBaseModel):
    coins: typing.Optional[DonateV1GetMyBalanceResponseCoins] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
