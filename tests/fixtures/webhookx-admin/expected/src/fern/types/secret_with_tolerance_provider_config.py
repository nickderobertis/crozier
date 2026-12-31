

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .secret_with_tolerance_provider_config_provider_config import SecretWithToleranceProviderConfigProviderConfig


class SecretWithToleranceProviderConfig(UniversalBaseModel):
    provider: str
    provider_config: SecretWithToleranceProviderConfigProviderConfig

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
