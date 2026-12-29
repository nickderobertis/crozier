

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .open_ai_assistant_message import OpenAiAssistantMessage


class OpenAiRequestMessagesItem_Assistant(UniversalBaseModel):
    value: OpenAiAssistantMessage
    role: typing.Literal["assistant"] = "assistant"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True


class OpenAiRequestMessagesItem_System(UniversalBaseModel):
    role: typing.Literal["system"] = "system"
    content: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class OpenAiRequestMessagesItem_Tool(UniversalBaseModel):
    role: typing.Literal["tool"] = "tool"
    tool_call_id: str
    content: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class OpenAiRequestMessagesItem_User(UniversalBaseModel):
    role: typing.Literal["user"] = "user"
    content: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


OpenAiRequestMessagesItem = typing_extensions.Annotated[
    typing.Union[
        OpenAiRequestMessagesItem_Assistant,
        OpenAiRequestMessagesItem_System,
        OpenAiRequestMessagesItem_Tool,
        OpenAiRequestMessagesItem_User,
    ],
    pydantic.Field(discriminator="role"),
]
