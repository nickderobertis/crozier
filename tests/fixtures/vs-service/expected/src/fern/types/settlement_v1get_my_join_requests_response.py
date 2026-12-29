

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .settlement_v1join_request import SettlementV1JoinRequest


class SettlementV1GetMyJoinRequestsResponse(UniversalBaseModel):
    join_requests: typing.Optional[typing.List[SettlementV1JoinRequest]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
