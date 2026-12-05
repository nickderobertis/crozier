

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .metadata import Metadata
from .parallel_tool_calls import ParallelToolCalls
from .run_completion_usage import RunCompletionUsage
from .run_object_incomplete_details import RunObjectIncompleteDetails
from .run_object_last_error import RunObjectLastError
from .run_object_object import RunObjectObject
from .run_object_required_action import RunObjectRequiredAction
from .run_object_response_format import RunObjectResponseFormat
from .run_object_status import RunObjectStatus
from .run_object_tool_choice import RunObjectToolChoice
from .run_object_tools_item import RunObjectToolsItem
from .run_object_truncation_strategy import RunObjectTruncationStrategy


class RunObject(UniversalBaseModel):
    """
    Represents an execution run on a [thread](/docs/api-reference/threads).
    """

    id: str = pydantic.Field()
    """
    The identifier, which can be referenced in API endpoints.
    """

    object: RunObjectObject = pydantic.Field()
    """
    The object type, which is always `thread.run`.
    """

    created_at: int = pydantic.Field()
    """
    The Unix timestamp (in seconds) for when the run was created.
    """

    thread_id: str = pydantic.Field()
    """
    The ID of the [thread](/docs/api-reference/threads) that was executed on as a part of this run.
    """

    assistant_id: str = pydantic.Field()
    """
    The ID of the [assistant](/docs/api-reference/assistants) used for execution of this run.
    """

    status: RunObjectStatus = pydantic.Field()
    """
    The status of the run, which can be either `queued`, `in_progress`, `requires_action`, `cancelling`, `cancelled`, `failed`, `completed`, `incomplete`, or `expired`.
    """

    required_action: typing.Optional[RunObjectRequiredAction] = pydantic.Field(default=None)
    """
    Details on the action required to continue the run. Will be `null` if no action is required.
    """

    last_error: typing.Optional[RunObjectLastError] = pydantic.Field(default=None)
    """
    The last error associated with this run. Will be `null` if there are no errors.
    """

    expires_at: typing.Optional[int] = pydantic.Field(default=None)
    """
    The Unix timestamp (in seconds) for when the run will expire.
    """

    started_at: typing.Optional[int] = pydantic.Field(default=None)
    """
    The Unix timestamp (in seconds) for when the run was started.
    """

    cancelled_at: typing.Optional[int] = pydantic.Field(default=None)
    """
    The Unix timestamp (in seconds) for when the run was cancelled.
    """

    failed_at: typing.Optional[int] = pydantic.Field(default=None)
    """
    The Unix timestamp (in seconds) for when the run failed.
    """

    completed_at: typing.Optional[int] = pydantic.Field(default=None)
    """
    The Unix timestamp (in seconds) for when the run was completed.
    """

    incomplete_details: typing.Optional[RunObjectIncompleteDetails] = pydantic.Field(default=None)
    """
    Details on why the run is incomplete. Will be `null` if the run is not incomplete.
    """

    model: str = pydantic.Field()
    """
    The model that the [assistant](/docs/api-reference/assistants) used for this run.
    """

    instructions: str = pydantic.Field()
    """
    The instructions that the [assistant](/docs/api-reference/assistants) used for this run.
    """

    tools: typing.List[RunObjectToolsItem] = pydantic.Field()
    """
    The list of tools that the [assistant](/docs/api-reference/assistants) used for this run.
    """

    metadata: typing.Optional[Metadata] = None
    usage: typing.Optional[RunCompletionUsage] = None
    temperature: typing.Optional[float] = pydantic.Field(default=None)
    """
    The sampling temperature used for this run. If not set, defaults to 1.
    """

    top_p: typing.Optional[float] = pydantic.Field(default=None)
    """
    The nucleus sampling value used for this run. If not set, defaults to 1.
    """

    max_prompt_tokens: typing.Optional[int] = pydantic.Field(default=None)
    """
    The maximum number of prompt tokens specified to have been used over the course of the run.
    """

    max_completion_tokens: typing.Optional[int] = pydantic.Field(default=None)
    """
    The maximum number of completion tokens specified to have been used over the course of the run.
    """

    truncation_strategy: typing.Optional[RunObjectTruncationStrategy] = pydantic.Field(default=None)
    """
    Controls for how a thread will be truncated prior to the run. Use this to control the intial context window of the run.
    """

    tool_choice: typing.Optional[RunObjectToolChoice] = pydantic.Field(default=None)
    """
    Controls which (if any) tool is called by the model.
    `none` means the model will not call any tools and instead generates a message.
    `auto` is the default value and means the model can pick between generating a message or calling one or more tools.
    `required` means the model must call one or more tools before responding to the user.
    Specifying a particular tool like `{"type": "file_search"}` or `{"type": "function", "function": {"name": "my_function"}}` forces the model to call that tool.
    """

    parallel_tool_calls: ParallelToolCalls
    response_format: typing.Optional[RunObjectResponseFormat] = pydantic.Field(default=None)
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
