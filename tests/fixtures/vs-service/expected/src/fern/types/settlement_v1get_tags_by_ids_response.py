

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .settlement_v1settlement_tag import SettlementV1SettlementTag


class SettlementV1GetTagsByIdsResponse(UniversalBaseModel):
    tags: typing.List[SettlementV1SettlementTag]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
