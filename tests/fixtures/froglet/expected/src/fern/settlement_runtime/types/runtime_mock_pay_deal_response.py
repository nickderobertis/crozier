

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.lightning_wallet_intent import LightningWalletIntent
from ...types.requester_deal_record import RequesterDealRecord


class RuntimeMockPayDealResponse(UniversalBaseModel):
    deal: RequesterDealRecord
    payment_intent_path: typing.Optional[str] = None
    payment_intent: typing.Optional[LightningWalletIntent] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
