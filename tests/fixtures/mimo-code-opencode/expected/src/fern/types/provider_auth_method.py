

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .provider_auth_method_prompts_item import ProviderAuthMethodPromptsItem
from .provider_auth_method_type import ProviderAuthMethodType


class ProviderAuthMethod(UniversalBaseModel):
    type: ProviderAuthMethodType
    label: str
    prompts: typing.Optional[typing.List[ProviderAuthMethodPromptsItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
