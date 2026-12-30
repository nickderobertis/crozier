

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RegistrationView(UniversalBaseModel):
    aor: str
    contact: str
    socket: str
    transport: str
    user_agent: typing.Optional[str] = None
    call_id: typing.Optional[str] = None
    app_id: typing.Optional[str] = None
    created_at: str
    last_refresh: str
    expires_at: str
    granted_expires_seconds: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
