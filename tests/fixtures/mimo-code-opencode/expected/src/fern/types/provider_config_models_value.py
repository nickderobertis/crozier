

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .provider_config_models_value_cache_prompt_ttl import ProviderConfigModelsValueCachePromptTtl
from .provider_config_models_value_cost import ProviderConfigModelsValueCost
from .provider_config_models_value_interleaved import ProviderConfigModelsValueInterleaved
from .provider_config_models_value_limit import ProviderConfigModelsValueLimit
from .provider_config_models_value_modalities import ProviderConfigModelsValueModalities
from .provider_config_models_value_provider import ProviderConfigModelsValueProvider
from .provider_config_models_value_status import ProviderConfigModelsValueStatus
from .provider_config_models_value_variants_value import ProviderConfigModelsValueVariantsValue


class ProviderConfigModelsValue(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    family: typing.Optional[str] = None
    release_date: typing.Optional[str] = None
    attachment: typing.Optional[bool] = None
    reasoning: typing.Optional[bool] = None
    temperature: typing.Optional[bool] = None
    tool_call: typing.Optional[bool] = None
    interleaved: typing.Optional[ProviderConfigModelsValueInterleaved] = None
    cost: typing.Optional[ProviderConfigModelsValueCost] = None
    limit: typing.Optional[ProviderConfigModelsValueLimit] = None
    modalities: typing.Optional[ProviderConfigModelsValueModalities] = None
    experimental: typing.Optional[bool] = None
    status: typing.Optional[ProviderConfigModelsValueStatus] = None
    cache_prompt_ttl: typing_extensions.Annotated[
        typing.Optional[ProviderConfigModelsValueCachePromptTtl],
        FieldMetadata(alias="cachePromptTTL"),
        pydantic.Field(
            alias="cachePromptTTL",
            description="Prompt-cache breakpoint TTL for Anthropic/OpenRouter. '1h' keeps the cached prefix alive for one hour (2x write cost) instead of the 5m default. Ignored by providers whose SDK doesn't support a cache TTL.",
        ),
    ] = None
    """
    Prompt-cache breakpoint TTL for Anthropic/OpenRouter. '1h' keeps the cached prefix alive for one hour (2x write cost) instead of the 5m default. Ignored by providers whose SDK doesn't support a cache TTL.
    """

    provider: typing.Optional[ProviderConfigModelsValueProvider] = None
    options: typing.Optional[typing.Dict[str, typing.Any]] = None
    headers: typing.Optional[typing.Dict[str, str]] = None
    variants: typing.Optional[typing.Dict[str, ProviderConfigModelsValueVariantsValue]] = pydantic.Field(default=None)
    """
    Variant-specific configuration
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
