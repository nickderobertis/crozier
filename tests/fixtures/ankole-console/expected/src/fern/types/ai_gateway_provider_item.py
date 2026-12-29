

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ai_gateway_credential_pool import AiGatewayCredentialPool


class AiGatewayProviderItem(UniversalBaseModel):
    base_url: typing.Optional[str] = None
    connection_options: typing.Dict[str, typing.Any]
    credential_pool: AiGatewayCredentialPool
    disabled_at: typing.Optional[str] = None
    id: str
    provider_id: str
    provider_kind: str
    provider_metadata: typing.Dict[str, typing.Any]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
