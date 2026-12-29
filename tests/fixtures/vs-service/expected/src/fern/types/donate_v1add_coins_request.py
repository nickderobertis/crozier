

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .donate_v1add_coins_request_amount import DonateV1AddCoinsRequestAmount


class DonateV1AddCoinsRequest(UniversalBaseModel):
    player_id: typing.Optional[str] = None
    player_name: typing.Optional[str] = None
    amount: typing.Optional[DonateV1AddCoinsRequestAmount] = None
    reason: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
