

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .open_ai_chat_model_request_format import OpenAiChatModelRequestFormat
from .open_ai_chat_model_request_type import OpenAiChatModelRequestType


class OpenAiChatModelRequest(UniversalBaseModel):
    """
    Mapping of the model for the OpenAI-compatible endpoint.

    Attributes:
        type (str): The type of the model, e.g. "chat"
        name (str): The name of the model. This name will be used both to load model configuration from the HuggingFace Hub and in the OpenAI-compatible endpoint.
        format (str): The format of the model, i.e. "openai".
        prefix (str): The `base_url` prefix: `http://hostname/{prefix}/chat/completions`. Defaults to `/v1`.
    """

    type: typing.Optional[OpenAiChatModelRequestType] = pydantic.Field(default=None)
    """
    The type of the model
    """

    name: str = pydantic.Field()
    """
    The name of the model
    """

    format: OpenAiChatModelRequestFormat = pydantic.Field()
    """
    The serving format. Must be set to `openai`
    """

    prefix: typing.Optional[str] = pydantic.Field(default=None)
    """
    The `base_url` prefix (after hostname)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
