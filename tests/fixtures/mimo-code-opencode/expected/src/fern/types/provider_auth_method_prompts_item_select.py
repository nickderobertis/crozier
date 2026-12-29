

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .provider_auth_method_prompts_item_select_options_item import ProviderAuthMethodPromptsItemSelectOptionsItem
from .provider_auth_method_prompts_item_select_when import ProviderAuthMethodPromptsItemSelectWhen


class ProviderAuthMethodPromptsItemSelect(UniversalBaseModel):
    key: str
    message: str
    options: typing.List[ProviderAuthMethodPromptsItemSelectOptionsItem]
    when: typing.Optional[ProviderAuthMethodPromptsItemSelectWhen] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
