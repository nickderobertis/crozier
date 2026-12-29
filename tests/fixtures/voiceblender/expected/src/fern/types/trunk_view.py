

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ipip_trunk_view import IpipTrunkView
from .sip_register_trunk_view import SipRegisterTrunkView


class TrunkView(UniversalBaseModel):
    id: str
    type: str
    app_id: typing.Optional[str] = None
    status: str
    last_error: typing.Optional[str] = None
    created_at: str
    sip_register: typing.Optional[SipRegisterTrunkView] = None
    ip_ip: typing.Optional[IpipTrunkView] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
