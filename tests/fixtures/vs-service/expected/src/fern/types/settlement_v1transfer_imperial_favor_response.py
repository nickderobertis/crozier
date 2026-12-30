

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .settlement_v1settlement import SettlementV1Settlement


class SettlementV1TransferImperialFavorResponse(UniversalBaseModel):
    from_settlement: typing.Optional[SettlementV1Settlement] = None
    to_settlement: typing.Optional[SettlementV1Settlement] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
