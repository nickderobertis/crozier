

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .settlement_v1deduct_imperial_favor_request_amount import SettlementV1DeductImperialFavorRequestAmount


class SettlementV1DeductImperialFavorRequest(UniversalBaseModel):
    settlement_id: str
    amount: SettlementV1DeductImperialFavorRequestAmount
    reason: typing.Optional[str] = pydantic.Field(default=None)
    """
    (OPTIONAL) 
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
