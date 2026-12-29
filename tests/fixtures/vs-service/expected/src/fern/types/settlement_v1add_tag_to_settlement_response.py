

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .settlement_v1settlement import SettlementV1Settlement


class SettlementV1AddTagToSettlementResponse(UniversalBaseModel):
    """
    Response from adding a tag to a settlement
    """

    settlement: typing.Optional[SettlementV1Settlement] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
