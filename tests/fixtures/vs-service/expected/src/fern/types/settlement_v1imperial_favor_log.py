

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .settlement_v1imperial_favor_log_amount import SettlementV1ImperialFavorLogAmount
from .settlement_v1imperial_favor_log_created_at import SettlementV1ImperialFavorLogCreatedAt


class SettlementV1ImperialFavorLog(UniversalBaseModel):
    id: typing.Optional[str] = None
    settlement_id: typing.Optional[str] = None
    admin_id: typing.Optional[str] = None
    amount: typing.Optional[SettlementV1ImperialFavorLogAmount] = None
    reason: typing.Optional[str] = None
    created_at: typing.Optional[SettlementV1ImperialFavorLogCreatedAt] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
