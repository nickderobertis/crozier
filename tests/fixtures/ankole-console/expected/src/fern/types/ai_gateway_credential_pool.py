

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ai_gateway_credential_pool_entry import AiGatewayCredentialPoolEntry
from .ai_gateway_credential_pool_strategy import AiGatewayCredentialPoolStrategy


class AiGatewayCredentialPool(UniversalBaseModel):
    entries: typing.List[AiGatewayCredentialPoolEntry]
    strategy: AiGatewayCredentialPoolStrategy

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
