

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_derivatives_api_v3self_trade_strategy_response_strategy import (
    GetDerivativesApiV3SelfTradeStrategyResponseStrategy,
)


class GetDerivativesApiV3SelfTradeStrategyResponse(UniversalBaseModel):
    server_time: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="serverTime"), pydantic.Field(alias="serverTime")
    ] = None
    result: typing.Optional[str] = None
    strategy: typing.Optional[GetDerivativesApiV3SelfTradeStrategyResponseStrategy] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
