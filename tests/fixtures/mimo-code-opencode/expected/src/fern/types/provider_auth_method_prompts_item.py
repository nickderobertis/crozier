

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .provider_auth_method_prompts_item_select_options_item import ProviderAuthMethodPromptsItemSelectOptionsItem
from .provider_auth_method_prompts_item_select_when import ProviderAuthMethodPromptsItemSelectWhen
from .provider_auth_method_prompts_item_text_when import ProviderAuthMethodPromptsItemTextWhen


class ProviderAuthMethodPromptsItem_Text(UniversalBaseModel):
    type: typing.Literal["text"] = "text"
    key: str
    message: str
    placeholder: typing.Optional[str] = None
    when: typing.Optional[ProviderAuthMethodPromptsItemTextWhen] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ProviderAuthMethodPromptsItem_Select(UniversalBaseModel):
    type: typing.Literal["select"] = "select"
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


ProviderAuthMethodPromptsItem = typing_extensions.Annotated[
    typing.Union[ProviderAuthMethodPromptsItem_Text, ProviderAuthMethodPromptsItem_Select],
    pydantic.Field(discriminator="type"),
]
