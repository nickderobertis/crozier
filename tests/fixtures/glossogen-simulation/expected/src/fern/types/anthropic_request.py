

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .anthropic_message import AnthropicMessage


class AnthropicRequest(UniversalBaseModel):
    """
    Drop-in Anthropic Messages API body (minus ``max_tokens`` and the trailing question).
    """

    model: str
    system: str
    messages: typing.List[AnthropicMessage]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
