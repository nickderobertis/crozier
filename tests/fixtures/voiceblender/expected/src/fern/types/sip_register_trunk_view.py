

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SipRegisterTrunkView(UniversalBaseModel):
    registrar_uri: str
    outbound_proxy: typing.Optional[str] = None
    aor: str
    username: typing.Optional[str] = None
    contact_uri: typing.Optional[str] = None
    requested_expires_seconds: int
    granted_expires_seconds: typing.Optional[int] = None
    last_registered_at: typing.Optional[str] = None
    next_refresh_at: typing.Optional[str] = None
    call_id: typing.Optional[str] = None
    cseq: typing.Optional[int] = None
    source_address: typing.Optional[str] = None
    tls_insecure_skip_verify: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
