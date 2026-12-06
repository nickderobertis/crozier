

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .realtime_conversation_item_with_reference_content_item_type import (
    RealtimeConversationItemWithReferenceContentItemType,
)


class RealtimeConversationItemWithReferenceContentItem(UniversalBaseModel):
    type: typing.Optional[RealtimeConversationItemWithReferenceContentItemType] = pydantic.Field(default=None)
    """
    The content type (`input_text`, `input_audio`, `item_reference`, `text`).
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    The text content, used for `input_text` and `text` content types.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    ID of a previous conversation item to reference (for `item_reference`
    content types in `response.create` events). These can reference both
    client and server created items.
    """

    audio: typing.Optional[str] = pydantic.Field(default=None)
    """
    Base64-encoded audio bytes, used for `input_audio` content type.
    """

    transcript: typing.Optional[str] = pydantic.Field(default=None)
    """
    The transcript of the audio, used for `input_audio` content type.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
