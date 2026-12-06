

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.response_format_json_schema_json_schema import ResponseFormatJsonSchemaJsonSchema


class CreateChatCompletionRequestResponseFormat_Text(UniversalBaseModel):
    """
    An object specifying the format that the model must output.

    Setting to `{ "type": "json_schema", "json_schema": {...} }` enables
    Structured Outputs which ensures the model will match your supplied JSON
    schema. Learn more in the [Structured Outputs
    guide](/docs/guides/structured-outputs).

    Setting to `{ "type": "json_object" }` enables JSON mode, which ensures
    the message the model generates is valid JSON.

    **Important:** when using JSON mode, you **must** also instruct the model
    to produce JSON yourself via a system or user message. Without this, the
    model may generate an unending stream of whitespace until the generation
    reaches the token limit, resulting in a long-running and seemingly "stuck"
    request. Also note that the message content may be partially cut off if
    `finish_reason="length"`, which indicates the generation exceeded
    `max_tokens` or the conversation exceeded the max context length.
    """

    type: typing.Literal["text"] = "text"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class CreateChatCompletionRequestResponseFormat_JsonObject(UniversalBaseModel):
    """
    An object specifying the format that the model must output.

    Setting to `{ "type": "json_schema", "json_schema": {...} }` enables
    Structured Outputs which ensures the model will match your supplied JSON
    schema. Learn more in the [Structured Outputs
    guide](/docs/guides/structured-outputs).

    Setting to `{ "type": "json_object" }` enables JSON mode, which ensures
    the message the model generates is valid JSON.

    **Important:** when using JSON mode, you **must** also instruct the model
    to produce JSON yourself via a system or user message. Without this, the
    model may generate an unending stream of whitespace until the generation
    reaches the token limit, resulting in a long-running and seemingly "stuck"
    request. Also note that the message content may be partially cut off if
    `finish_reason="length"`, which indicates the generation exceeded
    `max_tokens` or the conversation exceeded the max context length.
    """

    type: typing.Literal["json_object"] = "json_object"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class CreateChatCompletionRequestResponseFormat_JsonSchema(UniversalBaseModel):
    """
    An object specifying the format that the model must output.

    Setting to `{ "type": "json_schema", "json_schema": {...} }` enables
    Structured Outputs which ensures the model will match your supplied JSON
    schema. Learn more in the [Structured Outputs
    guide](/docs/guides/structured-outputs).

    Setting to `{ "type": "json_object" }` enables JSON mode, which ensures
    the message the model generates is valid JSON.

    **Important:** when using JSON mode, you **must** also instruct the model
    to produce JSON yourself via a system or user message. Without this, the
    model may generate an unending stream of whitespace until the generation
    reaches the token limit, resulting in a long-running and seemingly "stuck"
    request. Also note that the message content may be partially cut off if
    `finish_reason="length"`, which indicates the generation exceeded
    `max_tokens` or the conversation exceeded the max context length.
    """

    type: typing.Literal["json_schema"] = "json_schema"
    json_schema: ResponseFormatJsonSchemaJsonSchema

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


CreateChatCompletionRequestResponseFormat = typing_extensions.Annotated[
    typing.Union[
        CreateChatCompletionRequestResponseFormat_Text,
        CreateChatCompletionRequestResponseFormat_JsonObject,
        CreateChatCompletionRequestResponseFormat_JsonSchema,
    ],
    pydantic.Field(discriminator="type"),
]
