

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .settlement_v1imperial_favor_log import SettlementV1ImperialFavorLog


class SettlementV1ListImperialFavorLogsResponse(UniversalBaseModel):
    logs: typing.Optional[typing.List[SettlementV1ImperialFavorLog]] = None
    next_token: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
