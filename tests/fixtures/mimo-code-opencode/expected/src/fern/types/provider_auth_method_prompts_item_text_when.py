

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .provider_auth_method_prompts_item_text_when_op import ProviderAuthMethodPromptsItemTextWhenOp


class ProviderAuthMethodPromptsItemTextWhen(UniversalBaseModel):
    key: str
    op: ProviderAuthMethodPromptsItemTextWhenOp
    value: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
