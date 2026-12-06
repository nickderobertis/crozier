

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .model_capability import ModelCapability
from .provider_type import ProviderType


class ConfigModel(UniversalBaseModel):
    """
    Model configuration for frontend.
    """

    provider: str
    model: str
    max_context_size: int
    capabilities: typing.Optional[typing.List[ModelCapability]] = None
    name: str = pydantic.Field()
    """
    Model key in pythinker-code config (Config.models)
    """

    provider_type: ProviderType = pydantic.Field()
    """
    Provider type (LLMProvider.type)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
