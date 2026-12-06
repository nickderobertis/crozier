

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .chat_completion_request_developer_message_content import ChatCompletionRequestDeveloperMessageContent


class ChatCompletionRequestDeveloperMessage(UniversalBaseModel):
    """
    Developer-provided instructions that the model should follow, regardless of
    messages sent by the user. With o1 models and newer, `developer` messages
    replace the previous `system` messages.
    """

    content: ChatCompletionRequestDeveloperMessageContent = pydantic.Field()
    """
    The contents of the developer message.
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
