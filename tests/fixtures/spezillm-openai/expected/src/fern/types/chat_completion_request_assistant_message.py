

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .chat_completion_message_tool_calls import ChatCompletionMessageToolCalls
from .chat_completion_request_assistant_message_audio import ChatCompletionRequestAssistantMessageAudio
from .chat_completion_request_assistant_message_content import ChatCompletionRequestAssistantMessageContent
from .chat_completion_request_assistant_message_role import ChatCompletionRequestAssistantMessageRole


class ChatCompletionRequestAssistantMessage(UniversalBaseModel):
    """
    Messages sent by the model in response to user messages.
    """

    content: typing.Optional[ChatCompletionRequestAssistantMessageContent] = pydantic.Field(default=None)
    """
    The contents of the assistant message. Required unless `tool_calls` or `function_call` is specified.
    """

    refusal: typing.Optional[str] = pydantic.Field(default=None)
    """
    The refusal message by the assistant.
    """

    role: ChatCompletionRequestAssistantMessageRole = pydantic.Field()
    """
    The role of the messages author, in this case `assistant`.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    An optional name for the participant. Provides the model information to differentiate between participants of the same role.
    """

    audio: typing.Optional[ChatCompletionRequestAssistantMessageAudio] = pydantic.Field(default=None)
    """
    Data about a previous audio response from the model. 
    [Learn more](/docs/guides/audio).
    """

    tool_calls: typing.Optional[ChatCompletionMessageToolCalls] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
