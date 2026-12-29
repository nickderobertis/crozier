

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .settlement_v1transfer_imperial_favor_request_amount import SettlementV1TransferImperialFavorRequestAmount


class SettlementV1TransferImperialFavorRequest(UniversalBaseModel):
    from_settlement_id: str
    to_settlement_id: str
    amount: SettlementV1TransferImperialFavorRequestAmount

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
