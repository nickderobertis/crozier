

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .anthropic_model_item_response_type import AnthropicModelItemResponseType
from .model_capabilities import ModelCapabilities


class AnthropicModelItemResponse(UniversalBaseModel):
    id: str
    type: typing.Optional[AnthropicModelItemResponseType] = None
    display_name: str
    created_at: str
    max_input_tokens: int
    max_tokens: int
    capabilities: typing.Optional[ModelCapabilities] = None
    alias_of: typing.Optional[str] = None
    retires_on: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
