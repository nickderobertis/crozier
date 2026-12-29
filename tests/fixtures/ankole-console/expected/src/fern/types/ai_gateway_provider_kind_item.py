

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ai_gateway_provider_setting import AiGatewayProviderSetting


class AiGatewayProviderKindItem(UniversalBaseModel):
    capabilities: typing.List[str]
    capability_specs: typing.List[typing.Dict[str, typing.Any]]
    connection_options: typing.List[str]
    credential_options: typing.List[str]
    default_base_url: typing.Optional[str] = None
    label: typing.Dict[str, str]
    provider_kind: str
    runtime_provider_options: typing.List[str]
    settings: typing.List[AiGatewayProviderSetting]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
