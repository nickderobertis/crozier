

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .chat_completion_request_tool_message_content import ChatCompletionRequestToolMessageContent
from .chat_completion_request_tool_message_role import ChatCompletionRequestToolMessageRole


class ChatCompletionRequestToolMessage(UniversalBaseModel):
    role: ChatCompletionRequestToolMessageRole = pydantic.Field()
    """
    The role of the messages author, in this case `tool`.
    """

    content: ChatCompletionRequestToolMessageContent = pydantic.Field()
    """
    The contents of the tool message.
    """

    tool_call_id: str = pydantic.Field()
    """
    Tool call that this message is responding to.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
