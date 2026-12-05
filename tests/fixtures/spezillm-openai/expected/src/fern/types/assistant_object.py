

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .assistant_object_object import AssistantObjectObject
from .assistant_object_response_format import AssistantObjectResponseFormat
from .assistant_object_tool_resources import AssistantObjectToolResources
from .assistant_object_tools_item import AssistantObjectToolsItem
from .metadata import Metadata


class AssistantObject(UniversalBaseModel):
    """
    Represents an `assistant` that can call the model and use tools.
    """

    id: str = pydantic.Field()
    """
    The identifier, which can be referenced in API endpoints.
    """

    object: AssistantObjectObject = pydantic.Field()
    """
    The object type, which is always `assistant`.
    """

    created_at: int = pydantic.Field()
    """
    The Unix timestamp (in seconds) for when the assistant was created.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the assistant. The maximum length is 256 characters.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    The description of the assistant. The maximum length is 512 characters.
    """

    model: str = pydantic.Field()
    """
    ID of the model to use. You can use the [List models](/docs/api-reference/models/list) API to see all of your available models, or see our [Model overview](/docs/models) for descriptions of them.
    """

    instructions: typing.Optional[str] = pydantic.Field(default=None)
    """
    The system instructions that the assistant uses. The maximum length is 256,000 characters.
    """

    tools: typing.List[AssistantObjectToolsItem] = pydantic.Field()
    """
    A list of tool enabled on the assistant. There can be a maximum of 128 tools per assistant. Tools can be of types `code_interpreter`, `file_search`, or `function`.
    """

    tool_resources: typing.Optional[AssistantObjectToolResources] = pydantic.Field(default=None)
    """
    A set of resources that are used by the assistant's tools. The resources are specific to the type of tool. For example, the `code_interpreter` tool requires a list of file IDs, while the `file_search` tool requires a list of vector store IDs.
    """

    metadata: typing.Optional[Metadata] = None
    temperature: typing.Optional[float] = pydantic.Field(default=None)
    """
    What sampling temperature to use, between 0 and 2. Higher values like 0.8 will make the output more random, while lower values like 0.2 will make it more focused and deterministic.
    """

    top_p: typing.Optional[float] = pydantic.Field(default=None)
    """
    An alternative to sampling with temperature, called nucleus sampling, where the model considers the results of the tokens with top_p probability mass. So 0.1 means only the tokens comprising the top 10% probability mass are considered.
    
    We generally recommend altering this or temperature but not both.
    """

    response_format: typing.Optional[AssistantObjectResponseFormat] = pydantic.Field(default=None)
    """
    Specifies the format that the model must output. Compatible with [GPT-4o](/docs/models#gpt-4o), [GPT-4 Turbo](/docs/models#gpt-4-turbo-and-gpt-4), and all GPT-3.5 Turbo models since `gpt-3.5-turbo-1106`.
    
    Setting to `{ "type": "json_schema", "json_schema": {...} }` enables Structured Outputs which ensures the model will match your supplied JSON schema. Learn more in the [Structured Outputs guide](/docs/guides/structured-outputs).
    
    Setting to `{ "type": "json_object" }` enables JSON mode, which ensures the message the model generates is valid JSON.
    
    **Important:** when using JSON mode, you **must** also instruct the model to produce JSON yourself via a system or user message. Without this, the model may generate an unending stream of whitespace until the generation reaches the token limit, resulting in a long-running and seemingly "stuck" request. Also note that the message content may be partially cut off if `finish_reason="length"`, which indicates the generation exceeded `max_tokens` or the conversation exceeded the max context length.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
