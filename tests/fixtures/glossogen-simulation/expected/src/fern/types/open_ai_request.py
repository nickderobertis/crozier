

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .open_ai_request_messages_item import OpenAiRequestMessagesItem


class OpenAiRequest(UniversalBaseModel):
    """
    Drop-in OpenAI Chat Completions body (minus the trailing question).
    """

    model: str
    messages: typing.List[OpenAiRequestMessagesItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
