

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .chat_completion_request_message_content_part_text_type import ChatCompletionRequestMessageContentPartTextType


class ChatCompletionRequestMessageContentPartText(UniversalBaseModel):
    """
    Learn about [text inputs](/docs/guides/text-generation).
    """

    type: ChatCompletionRequestMessageContentPartTextType = pydantic.Field()
    """
    The type of the content part.
    """

    text: str = pydantic.Field()
    """
    The text content.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
