

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .donate_v1add_coins_response_coins import DonateV1AddCoinsResponseCoins


class DonateV1AddCoinsResponse(UniversalBaseModel):
    coins: typing.Optional[DonateV1AddCoinsResponseCoins] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
