

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .tgi_chat_model_request_format import TgiChatModelRequestFormat
from .tgi_chat_model_request_type import TgiChatModelRequestType


class TgiChatModelRequest(UniversalBaseModel):
    """
    Mapping of the model for the OpenAI-compatible endpoint.

    Attributes:
        type (str): The type of the model, e.g. "chat"
        name (str): The name of the model. This name will be used both to load model configuration from the HuggingFace Hub and in the OpenAI-compatible endpoint.
        format (str): The format of the model, e.g. "tgi" if the model is served with HuggingFace's Text Generation Inference.
        chat_template (Optional[str]): The custom prompt template for the model. If not specified, the default prompt template from the HuggingFace Hub configuration will be used.
        eos_token (Optional[str]): The custom end of sentence token. If not specified, the default end of sentence token from the HuggingFace Hub configuration will be used.
    """

    type: typing.Optional[TgiChatModelRequestType] = pydantic.Field(default=None)
    """
    The type of the model
    """

    name: str = pydantic.Field()
    """
    The name of the model
    """

    format: TgiChatModelRequestFormat = pydantic.Field()
    """
    The serving format. Must be set to `tgi`
    """

    chat_template: typing.Optional[str] = pydantic.Field(default=None)
    """
    The custom prompt template for the model. If not specified, the default prompt template from the HuggingFace Hub configuration will be used
    """

    eos_token: typing.Optional[str] = pydantic.Field(default=None)
    """
    The custom end of sentence token. If not specified, the default end of sentence token from the HuggingFace Hub configuration will be used
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
