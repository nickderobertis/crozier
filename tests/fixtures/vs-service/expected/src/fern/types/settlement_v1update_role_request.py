

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .settlement_v1permission import SettlementV1Permission


class SettlementV1UpdateRoleRequest(UniversalBaseModel):
    settlement_id: str
    role_id: str
    name: typing.Optional[str] = None
    permissions: typing.Optional[typing.List[SettlementV1Permission]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
