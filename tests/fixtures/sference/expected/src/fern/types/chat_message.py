

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .chat_message_content import ChatMessageContent


class ChatMessage(UniversalBaseModel):
    role: str
    content: typing.Optional[ChatMessageContent] = None
    tool_calls: typing.Optional[typing.List[typing.Any]] = None
    tool_call_id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    reasoning_content: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
