

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .chat_completion_request_assistant_message import ChatCompletionRequestAssistantMessage


class FineTuneChatCompletionRequestAssistantMessage(ChatCompletionRequestAssistantMessage):
    weight: typing.Optional[int] = pydantic.Field(default=None)
    """
    Controls whether the assistant message is trained against (0 or 1)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
