

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ai_gateway_credential_pool_entry_status import AiGatewayCredentialPoolEntryStatus


class AiGatewayCredentialPoolEntry(UniversalBaseModel):
    account_id: typing.Optional[str] = None
    auth_type: typing.Optional[str] = None
    credential_present: bool
    disabled_at: typing.Optional[str] = None
    email: typing.Optional[str] = None
    id: str
    label: str
    last_error_code: typing.Optional[str] = None
    last_error_message: typing.Optional[str] = None
    last_error_reason: typing.Optional[str] = None
    last_refresh: typing.Optional[str] = None
    last_selected_at: typing.Optional[str] = None
    plan_type: typing.Optional[str] = None
    priority: int
    provider_status: typing.Optional[int] = None
    rate_limits: typing.Dict[str, typing.Any]
    reauth_required: typing.Optional[bool] = None
    request_count: int
    retry_at: typing.Optional[str] = None
    source: str
    status: AiGatewayCredentialPoolEntryStatus
    usage: typing.Dict[str, typing.Any]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
