

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AnthropicMessageContentItem_Text(UniversalBaseModel):
    type: typing.Literal["text"] = "text"
    text: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class AnthropicMessageContentItem_ToolResult(UniversalBaseModel):
    type: typing.Literal["tool_result"] = "tool_result"
    tool_use_id: str
    content: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class AnthropicMessageContentItem_ToolUse(UniversalBaseModel):
    type: typing.Literal["tool_use"] = "tool_use"
    id: str
    name: str
    input: typing.Dict[str, typing.Any]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


AnthropicMessageContentItem = typing_extensions.Annotated[
    typing.Union[
        AnthropicMessageContentItem_Text, AnthropicMessageContentItem_ToolResult, AnthropicMessageContentItem_ToolUse
    ],
    pydantic.Field(discriminator="type"),
]
