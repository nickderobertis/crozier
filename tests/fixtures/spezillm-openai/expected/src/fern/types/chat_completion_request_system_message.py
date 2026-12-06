

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .chat_completion_request_system_message_content import ChatCompletionRequestSystemMessageContent
from .chat_completion_request_system_message_role import ChatCompletionRequestSystemMessageRole


class ChatCompletionRequestSystemMessage(UniversalBaseModel):
    """
    Developer-provided instructions that the model should follow, regardless of
    messages sent by the user. With o1 models and newer, use `developer` messages
    for this purpose instead.
    """

    content: ChatCompletionRequestSystemMessageContent = pydantic.Field()
    """
    The contents of the system message.
    """

    role: ChatCompletionRequestSystemMessageRole = pydantic.Field()
    """
    The role of the messages author, in this case `system`.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    An optional name for the participant. Provides the model information to differentiate between participants of the same role.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
