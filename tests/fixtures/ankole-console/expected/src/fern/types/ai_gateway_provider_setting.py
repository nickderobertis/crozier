

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ai_gateway_provider_setting_scope import AiGatewayProviderSettingScope
from .ai_gateway_provider_setting_type import AiGatewayProviderSettingType
from .json_value import JsonValue


class AiGatewayProviderSetting(UniversalBaseModel):
    advanced: bool
    default: typing.Optional[JsonValue] = None
    encrypted: bool
    key: str
    options: typing.List[str]
    required: bool
    scope: AiGatewayProviderSettingScope
    type: AiGatewayProviderSettingType

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
