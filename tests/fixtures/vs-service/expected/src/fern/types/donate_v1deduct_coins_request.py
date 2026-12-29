

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .donate_v1deduct_coins_request_amount import DonateV1DeductCoinsRequestAmount


class DonateV1DeductCoinsRequest(UniversalBaseModel):
    player_id: typing.Optional[str] = None
    amount: typing.Optional[DonateV1DeductCoinsRequestAmount] = None
    reason: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
