

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.assistant_object import AssistantObject
from ..types.create_message_request import CreateMessageRequest
from ..types.create_message_request_attachments_item import CreateMessageRequestAttachmentsItem
from ..types.create_message_request_content import CreateMessageRequestContent
from ..types.create_message_request_role import CreateMessageRequestRole
from ..types.create_thread_request import CreateThreadRequest
from ..types.create_thread_request_tool_resources import CreateThreadRequestToolResources
from ..types.delete_assistant_response import DeleteAssistantResponse
from ..types.delete_message_response import DeleteMessageResponse
from ..types.delete_thread_response import DeleteThreadResponse
from ..types.list_assistants_response import ListAssistantsResponse
from ..types.list_messages_response import ListMessagesResponse
from ..types.list_run_steps_response import ListRunStepsResponse
from ..types.list_runs_response import ListRunsResponse
from ..types.message_object import MessageObject
from ..types.metadata import Metadata
from ..types.parallel_tool_calls import ParallelToolCalls
from ..types.reasoning_effort import ReasoningEffort
from ..types.run_object import RunObject
from ..types.run_step_object import RunStepObject
from ..types.thread_object import ThreadObject
from .raw_client import AsyncRawAssistantsClient, RawAssistantsClient
from .types.create_assistant_request_model import CreateAssistantRequestModel
from .types.create_assistant_request_response_format import CreateAssistantRequestResponseFormat
from .types.create_assistant_request_tool_resources import CreateAssistantRequestToolResources
from .types.create_assistant_request_tools_item import CreateAssistantRequestToolsItem
from .types.create_run_request_include_item import CreateRunRequestIncludeItem
from .types.create_run_request_model import CreateRunRequestModel
from .types.create_run_request_response_format import CreateRunRequestResponseFormat
from .types.create_run_request_tool_choice import CreateRunRequestToolChoice
from .types.create_run_request_tools_item import CreateRunRequestToolsItem
from .types.create_run_request_truncation_strategy import CreateRunRequestTruncationStrategy
from .types.create_thread_and_run_request_model import CreateThreadAndRunRequestModel
from .types.create_thread_and_run_request_response_format import CreateThreadAndRunRequestResponseFormat
from .types.create_thread_and_run_request_tool_choice import CreateThreadAndRunRequestToolChoice
from .types.create_thread_and_run_request_tool_resources import CreateThreadAndRunRequestToolResources
from .types.create_thread_and_run_request_tools_item import CreateThreadAndRunRequestToolsItem
from .types.create_thread_and_run_request_truncation_strategy import CreateThreadAndRunRequestTruncationStrategy
from .types.get_run_step_request_include_item import GetRunStepRequestIncludeItem
from .types.list_assistants_request_order import ListAssistantsRequestOrder
from .types.list_messages_request_order import ListMessagesRequestOrder
from .types.list_run_steps_request_include_item import ListRunStepsRequestIncludeItem
from .types.list_run_steps_request_order import ListRunStepsRequestOrder
from .types.list_runs_request_order import ListRunsRequestOrder
from .types.modify_assistant_request_model import ModifyAssistantRequestModel
from .types.modify_assistant_request_response_format import ModifyAssistantRequestResponseFormat
from .types.modify_assistant_request_tool_resources import ModifyAssistantRequestToolResources
from .types.modify_assistant_request_tools_item import ModifyAssistantRequestToolsItem
from .types.modify_thread_request_tool_resources import ModifyThreadRequestToolResources
from .types.submit_tool_outputs_run_request_tool_outputs_item import SubmitToolOutputsRunRequestToolOutputsItem


OMIT = typing.cast(typing.Any, ...)


class AssistantsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAssistantsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAssistantsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAssistantsClient
        """
        return self._raw_client

    def list_assistants(
        self,
        *,
        limit: typing.Optional[int] = None,
        order: typing.Optional[ListAssistantsRequestOrder] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListAssistantsResponse:
        """
        Parameters
        ----------
        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

        order : typing.Optional[ListAssistantsRequestOrder]
            Sort order by the `created_at` timestamp of the objects. `asc` for ascending order and `desc` for descending order.

        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        before : typing.Optional[str]
            A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, starting with obj_foo, your subsequent call can include before=obj_foo in order to fetch the previous page of the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListAssistantsResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assistants.list_assistants()
        """
        _response = self._raw_client.list_assistants(
            limit=limit, order=order, after=after, before=before, request_options=request_options
        )
        return _response.data

    def create_assistant(
        self,
        *,
        model: CreateAssistantRequestModel,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        instructions: typing.Optional[str] = OMIT,
        reasoning_effort: typing.Optional[ReasoningEffort] = OMIT,
        tools: typing.Optional[typing.Sequence[CreateAssistantRequestToolsItem]] = OMIT,
        tool_resources: typing.Optional[CreateAssistantRequestToolResources] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        temperature: typing.Optional[float] = OMIT,
        top_p: typing.Optional[float] = OMIT,
        response_format: typing.Optional[CreateAssistantRequestResponseFormat] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AssistantObject:
        """
        Parameters
        ----------
        model : CreateAssistantRequestModel
            ID of the model to use. You can use the [List models](/docs/api-reference/models/list) API to see all of your available models, or see our [Model overview](/docs/models) for descriptions of them.

        name : typing.Optional[str]
            The name of the assistant. The maximum length is 256 characters.

        description : typing.Optional[str]
            The description of the assistant. The maximum length is 512 characters.

        instructions : typing.Optional[str]
            The system instructions that the assistant uses. The maximum length is 256,000 characters.

        reasoning_effort : typing.Optional[ReasoningEffort]

        tools : typing.Optional[typing.Sequence[CreateAssistantRequestToolsItem]]
            A list of tool enabled on the assistant. There can be a maximum of 128 tools per assistant. Tools can be of types `code_interpreter`, `file_search`, or `function`.

        tool_resources : typing.Optional[CreateAssistantRequestToolResources]
            A set of resources that are used by the assistant's tools. The resources are specific to the type of tool. For example, the `code_interpreter` tool requires a list of file IDs, while the `file_search` tool requires a list of vector store IDs.

        metadata : typing.Optional[Metadata]

        temperature : typing.Optional[float]
            What sampling temperature to use, between 0 and 2. Higher values like 0.8 will make the output more random, while lower values like 0.2 will make it more focused and deterministic.

        top_p : typing.Optional[float]
            An alternative to sampling with temperature, called nucleus sampling, where the model considers the results of the tokens with top_p probability mass. So 0.1 means only the tokens comprising the top 10% probability mass are considered.

            We generally recommend altering this or temperature but not both.

        response_format : typing.Optional[CreateAssistantRequestResponseFormat]
            Specifies the format that the model must output. Compatible with [GPT-4o](/docs/models#gpt-4o), [GPT-4 Turbo](/docs/models#gpt-4-turbo-and-gpt-4), and all GPT-3.5 Turbo models since `gpt-3.5-turbo-1106`.

            Setting to `{ "type": "json_schema", "json_schema": {...} }` enables Structured Outputs which ensures the model will match your supplied JSON schema. Learn more in the [Structured Outputs guide](/docs/guides/structured-outputs).

            Setting to `{ "type": "json_object" }` enables JSON mode, which ensures the message the model generates is valid JSON.

            **Important:** when using JSON mode, you **must** also instruct the model to produce JSON yourself via a system or user message. Without this, the model may generate an unending stream of whitespace until the generation reaches the token limit, resulting in a long-running and seemingly "stuck" request. Also note that the message content may be partially cut off if `finish_reason="length"`, which indicates the generation exceeded `max_tokens` or the conversation exceeded the max context length.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssistantObject
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assistants.create_assistant(
            model="o3-mini",
        )
        """
        _response = self._raw_client.create_assistant(
            model=model,
            name=name,
            description=description,
            instructions=instructions,
            reasoning_effort=reasoning_effort,
            tools=tools,
            tool_resources=tool_resources,
            metadata=metadata,
            temperature=temperature,
            top_p=top_p,
            response_format=response_format,
            request_options=request_options,
        )
        return _response.data

    def get_assistant(
        self, assistant_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AssistantObject:
        """
        Parameters
        ----------
        assistant_id : str
            The ID of the assistant to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssistantObject
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assistants.get_assistant(
            assistant_id="assistant_id",
        )
        """
        _response = self._raw_client.get_assistant(assistant_id, request_options=request_options)
        return _response.data

    def modify_assistant(
        self,
        assistant_id: str,
        *,
        model: typing.Optional[ModifyAssistantRequestModel] = OMIT,
        reasoning_effort: typing.Optional[ReasoningEffort] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        instructions: typing.Optional[str] = OMIT,
        tools: typing.Optional[typing.Sequence[ModifyAssistantRequestToolsItem]] = OMIT,
        tool_resources: typing.Optional[ModifyAssistantRequestToolResources] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        temperature: typing.Optional[float] = OMIT,
        top_p: typing.Optional[float] = OMIT,
        response_format: typing.Optional[ModifyAssistantRequestResponseFormat] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AssistantObject:
        """
        Parameters
        ----------
        assistant_id : str
            The ID of the assistant to modify.

        model : typing.Optional[ModifyAssistantRequestModel]
            ID of the model to use. You can use the [List models](/docs/api-reference/models/list) API to see all of your available models, or see our [Model overview](/docs/models) for descriptions of them.

        reasoning_effort : typing.Optional[ReasoningEffort]

        name : typing.Optional[str]
            The name of the assistant. The maximum length is 256 characters.

        description : typing.Optional[str]
            The description of the assistant. The maximum length is 512 characters.

        instructions : typing.Optional[str]
            The system instructions that the assistant uses. The maximum length is 256,000 characters.

        tools : typing.Optional[typing.Sequence[ModifyAssistantRequestToolsItem]]
            A list of tool enabled on the assistant. There can be a maximum of 128 tools per assistant. Tools can be of types `code_interpreter`, `file_search`, or `function`.

        tool_resources : typing.Optional[ModifyAssistantRequestToolResources]
            A set of resources that are used by the assistant's tools. The resources are specific to the type of tool. For example, the `code_interpreter` tool requires a list of file IDs, while the `file_search` tool requires a list of vector store IDs.

        metadata : typing.Optional[Metadata]

        temperature : typing.Optional[float]
            What sampling temperature to use, between 0 and 2. Higher values like 0.8 will make the output more random, while lower values like 0.2 will make it more focused and deterministic.

        top_p : typing.Optional[float]
            An alternative to sampling with temperature, called nucleus sampling, where the model considers the results of the tokens with top_p probability mass. So 0.1 means only the tokens comprising the top 10% probability mass are considered.

            We generally recommend altering this or temperature but not both.

        response_format : typing.Optional[ModifyAssistantRequestResponseFormat]
            Specifies the format that the model must output. Compatible with [GPT-4o](/docs/models#gpt-4o), [GPT-4 Turbo](/docs/models#gpt-4-turbo-and-gpt-4), and all GPT-3.5 Turbo models since `gpt-3.5-turbo-1106`.

            Setting to `{ "type": "json_schema", "json_schema": {...} }` enables Structured Outputs which ensures the model will match your supplied JSON schema. Learn more in the [Structured Outputs guide](/docs/guides/structured-outputs).

            Setting to `{ "type": "json_object" }` enables JSON mode, which ensures the message the model generates is valid JSON.

            **Important:** when using JSON mode, you **must** also instruct the model to produce JSON yourself via a system or user message. Without this, the model may generate an unending stream of whitespace until the generation reaches the token limit, resulting in a long-running and seemingly "stuck" request. Also note that the message content may be partially cut off if `finish_reason="length"`, which indicates the generation exceeded `max_tokens` or the conversation exceeded the max context length.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssistantObject
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assistants.modify_assistant(
            assistant_id="assistant_id",
        )
        """
        _response = self._raw_client.modify_assistant(
            assistant_id,
            model=model,
            reasoning_effort=reasoning_effort,
            name=name,
            description=description,
            instructions=instructions,
            tools=tools,
            tool_resources=tool_resources,
            metadata=metadata,
            temperature=temperature,
            top_p=top_p,
            response_format=response_format,
            request_options=request_options,
        )
        return _response.data

    def delete_assistant(
        self, assistant_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteAssistantResponse:
        """
        Parameters
        ----------
        assistant_id : str
            The ID of the assistant to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteAssistantResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assistants.delete_assistant(
            assistant_id="assistant_id",
        )
        """
        _response = self._raw_client.delete_assistant(assistant_id, request_options=request_options)
        return _response.data

    def create_thread(
        self,
        *,
        messages: typing.Optional[typing.Sequence[CreateMessageRequest]] = OMIT,
        tool_resources: typing.Optional[CreateThreadRequestToolResources] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ThreadObject:
        """
        Parameters
        ----------
        messages : typing.Optional[typing.Sequence[CreateMessageRequest]]
            A list of [messages](/docs/api-reference/messages) to start the thread with.

        tool_resources : typing.Optional[CreateThreadRequestToolResources]
            A set of resources that are made available to the assistant's tools in this thread. The resources are specific to the type of tool. For example, the `code_interpreter` tool requires a list of file IDs, while the `file_search` tool requires a list of vector store IDs.

        metadata : typing.Optional[Metadata]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ThreadObject
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assistants.create_thread()
        """
        _response = self._raw_client.create_thread(
            messages=messages, tool_resources=tool_resources, metadata=metadata, request_options=request_options
        )
        return _response.data

    def create_thread_and_run(
        self,
        *,
        assistant_id: str,
        thread: typing.Optional[CreateThreadRequest] = OMIT,
        model: typing.Optional[CreateThreadAndRunRequestModel] = OMIT,
        instructions: typing.Optional[str] = OMIT,
        tools: typing.Optional[typing.Sequence[CreateThreadAndRunRequestToolsItem]] = OMIT,
        tool_resources: typing.Optional[CreateThreadAndRunRequestToolResources] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        temperature: typing.Optional[float] = OMIT,
        top_p: typing.Optional[float] = OMIT,
        stream: typing.Optional[bool] = OMIT,
        max_prompt_tokens: typing.Optional[int] = OMIT,
        max_completion_tokens: typing.Optional[int] = OMIT,
        truncation_strategy: typing.Optional[CreateThreadAndRunRequestTruncationStrategy] = OMIT,
        tool_choice: typing.Optional[CreateThreadAndRunRequestToolChoice] = OMIT,
        parallel_tool_calls: typing.Optional[ParallelToolCalls] = OMIT,
        response_format: typing.Optional[CreateThreadAndRunRequestResponseFormat] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunObject:
        """
        Parameters
        ----------
        assistant_id : str
            The ID of the [assistant](/docs/api-reference/assistants) to use to execute this run.

        thread : typing.Optional[CreateThreadRequest]

        model : typing.Optional[CreateThreadAndRunRequestModel]
            The ID of the [Model](/docs/api-reference/models) to be used to execute this run. If a value is provided here, it will override the model associated with the assistant. If not, the model associated with the assistant will be used.

        instructions : typing.Optional[str]
            Override the default system message of the assistant. This is useful for modifying the behavior on a per-run basis.

        tools : typing.Optional[typing.Sequence[CreateThreadAndRunRequestToolsItem]]
            Override the tools the assistant can use for this run. This is useful for modifying the behavior on a per-run basis.

        tool_resources : typing.Optional[CreateThreadAndRunRequestToolResources]
            A set of resources that are used by the assistant's tools. The resources are specific to the type of tool. For example, the `code_interpreter` tool requires a list of file IDs, while the `file_search` tool requires a list of vector store IDs.

        metadata : typing.Optional[Metadata]

        temperature : typing.Optional[float]
            What sampling temperature to use, between 0 and 2. Higher values like 0.8 will make the output more random, while lower values like 0.2 will make it more focused and deterministic.

        top_p : typing.Optional[float]
            An alternative to sampling with temperature, called nucleus sampling, where the model considers the results of the tokens with top_p probability mass. So 0.1 means only the tokens comprising the top 10% probability mass are considered.

            We generally recommend altering this or temperature but not both.

        stream : typing.Optional[bool]
            If `true`, returns a stream of events that happen during the Run as server-sent events, terminating when the Run enters a terminal state with a `data: [DONE]` message.

        max_prompt_tokens : typing.Optional[int]
            The maximum number of prompt tokens that may be used over the course of the run. The run will make a best effort to use only the number of prompt tokens specified, across multiple turns of the run. If the run exceeds the number of prompt tokens specified, the run will end with status `incomplete`. See `incomplete_details` for more info.

        max_completion_tokens : typing.Optional[int]
            The maximum number of completion tokens that may be used over the course of the run. The run will make a best effort to use only the number of completion tokens specified, across multiple turns of the run. If the run exceeds the number of completion tokens specified, the run will end with status `incomplete`. See `incomplete_details` for more info.

        truncation_strategy : typing.Optional[CreateThreadAndRunRequestTruncationStrategy]
            Controls for how a thread will be truncated prior to the run. Use this to control the intial context window of the run.

        tool_choice : typing.Optional[CreateThreadAndRunRequestToolChoice]
            Controls which (if any) tool is called by the model.
            `none` means the model will not call any tools and instead generates a message.
            `auto` is the default value and means the model can pick between generating a message or calling one or more tools.
            `required` means the model must call one or more tools before responding to the user.
            Specifying a particular tool like `{"type": "file_search"}` or `{"type": "function", "function": {"name": "my_function"}}` forces the model to call that tool.

        parallel_tool_calls : typing.Optional[ParallelToolCalls]

        response_format : typing.Optional[CreateThreadAndRunRequestResponseFormat]
            Specifies the format that the model must output. Compatible with [GPT-4o](/docs/models#gpt-4o), [GPT-4 Turbo](/docs/models#gpt-4-turbo-and-gpt-4), and all GPT-3.5 Turbo models since `gpt-3.5-turbo-1106`.

            Setting to `{ "type": "json_schema", "json_schema": {...} }` enables Structured Outputs which ensures the model will match your supplied JSON schema. Learn more in the [Structured Outputs guide](/docs/guides/structured-outputs).

            Setting to `{ "type": "json_object" }` enables JSON mode, which ensures the message the model generates is valid JSON.

            **Important:** when using JSON mode, you **must** also instruct the model to produce JSON yourself via a system or user message. Without this, the model may generate an unending stream of whitespace until the generation reaches the token limit, resulting in a long-running and seemingly "stuck" request. Also note that the message content may be partially cut off if `finish_reason="length"`, which indicates the generation exceeded `max_tokens` or the conversation exceeded the max context length.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunObject
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assistants.create_thread_and_run(
            assistant_id="assistant_id",
        )
        """
        _response = self._raw_client.create_thread_and_run(
            assistant_id=assistant_id,
            thread=thread,
            model=model,
            instructions=instructions,
            tools=tools,
            tool_resources=tool_resources,
            metadata=metadata,
            temperature=temperature,
            top_p=top_p,
            stream=stream,
            max_prompt_tokens=max_prompt_tokens,
            max_completion_tokens=max_completion_tokens,
            truncation_strategy=truncation_strategy,
            tool_choice=tool_choice,
            parallel_tool_calls=parallel_tool_calls,
            response_format=response_format,
            request_options=request_options,
        )
        return _response.data

    def get_thread(self, thread_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> ThreadObject:
        """
        Parameters
        ----------
        thread_id : str
            The ID of the thread to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ThreadObject
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assistants.get_thread(
            thread_id="thread_id",
        )
        """
        _response = self._raw_client.get_thread(thread_id, request_options=request_options)
        return _response.data

    def modify_thread(
        self,
        thread_id: str,
        *,
        tool_resources: typing.Optional[ModifyThreadRequestToolResources] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ThreadObject:
        """
        Parameters
        ----------
        thread_id : str
            The ID of the thread to modify. Only the `metadata` can be modified.

        tool_resources : typing.Optional[ModifyThreadRequestToolResources]
            A set of resources that are made available to the assistant's tools in this thread. The resources are specific to the type of tool. For example, the `code_interpreter` tool requires a list of file IDs, while the `file_search` tool requires a list of vector store IDs.

        metadata : typing.Optional[Metadata]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ThreadObject
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assistants.modify_thread(
            thread_id="thread_id",
        )
        """
        _response = self._raw_client.modify_thread(
            thread_id, tool_resources=tool_resources, metadata=metadata, request_options=request_options
        )
        return _response.data

    def delete_thread(
        self, thread_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteThreadResponse:
        """
        Parameters
        ----------
        thread_id : str
            The ID of the thread to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteThreadResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assistants.delete_thread(
            thread_id="thread_id",
        )
        """
        _response = self._raw_client.delete_thread(thread_id, request_options=request_options)
        return _response.data

    def list_messages(
        self,
        thread_id: str,
        *,
        limit: typing.Optional[int] = None,
        order: typing.Optional[ListMessagesRequestOrder] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        run_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListMessagesResponse:
        """
        Parameters
        ----------
        thread_id : str
            The ID of the [thread](/docs/api-reference/threads) the messages belong to.

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

        order : typing.Optional[ListMessagesRequestOrder]
            Sort order by the `created_at` timestamp of the objects. `asc` for ascending order and `desc` for descending order.

        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        before : typing.Optional[str]
            A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, starting with obj_foo, your subsequent call can include before=obj_foo in order to fetch the previous page of the list.

        run_id : typing.Optional[str]
            Filter messages by the run ID that generated them.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListMessagesResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assistants.list_messages(
            thread_id="thread_id",
        )
        """
        _response = self._raw_client.list_messages(
            thread_id,
            limit=limit,
            order=order,
            after=after,
            before=before,
            run_id=run_id,
            request_options=request_options,
        )
        return _response.data

    def create_message(
        self,
        thread_id: str,
        *,
        role: CreateMessageRequestRole,
        content: CreateMessageRequestContent,
        attachments: typing.Optional[typing.Sequence[CreateMessageRequestAttachmentsItem]] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MessageObject:
        """
        Parameters
        ----------
        thread_id : str
            The ID of the [thread](/docs/api-reference/threads) to create a message for.

        role : CreateMessageRequestRole
            The role of the entity that is creating the message. Allowed values include:
            - `user`: Indicates the message is sent by an actual user and should be used in most cases to represent user-generated messages.
            - `assistant`: Indicates the message is generated by the assistant. Use this value to insert messages from the assistant into the conversation.

        content : CreateMessageRequestContent

        attachments : typing.Optional[typing.Sequence[CreateMessageRequestAttachmentsItem]]
            A list of files attached to the message, and the tools they should be added to.

        metadata : typing.Optional[Metadata]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MessageObject
            OK

        Examples
        --------
        from fern import CreateMessageRequestRole, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assistants.create_message(
            thread_id="thread_id",
            role=CreateMessageRequestRole.USER,
            content="content",
        )
        """
        _response = self._raw_client.create_message(
            thread_id,
            role=role,
            content=content,
            attachments=attachments,
            metadata=metadata,
            request_options=request_options,
        )
        return _response.data

    def get_message(
        self, thread_id: str, message_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MessageObject:
        """
        Parameters
        ----------
        thread_id : str
            The ID of the [thread](/docs/api-reference/threads) to which this message belongs.

        message_id : str
            The ID of the message to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MessageObject
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assistants.get_message(
            thread_id="thread_id",
            message_id="message_id",
        )
        """
        _response = self._raw_client.get_message(thread_id, message_id, request_options=request_options)
        return _response.data

    def modify_message(
        self,
        thread_id: str,
        message_id: str,
        *,
        metadata: typing.Optional[Metadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MessageObject:
        """
        Parameters
        ----------
        thread_id : str
            The ID of the thread to which this message belongs.

        message_id : str
            The ID of the message to modify.

        metadata : typing.Optional[Metadata]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MessageObject
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assistants.modify_message(
            thread_id="thread_id",
            message_id="message_id",
        )
        """
        _response = self._raw_client.modify_message(
            thread_id, message_id, metadata=metadata, request_options=request_options
        )
        return _response.data

    def delete_message(
        self, thread_id: str, message_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteMessageResponse:
        """
        Parameters
        ----------
        thread_id : str
            The ID of the thread to which this message belongs.

        message_id : str
            The ID of the message to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteMessageResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assistants.delete_message(
            thread_id="thread_id",
            message_id="message_id",
        )
        """
        _response = self._raw_client.delete_message(thread_id, message_id, request_options=request_options)
        return _response.data

    def list_runs(
        self,
        thread_id: str,
        *,
        limit: typing.Optional[int] = None,
        order: typing.Optional[ListRunsRequestOrder] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListRunsResponse:
        """
        Parameters
        ----------
        thread_id : str
            The ID of the thread the run belongs to.

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

        order : typing.Optional[ListRunsRequestOrder]
            Sort order by the `created_at` timestamp of the objects. `asc` for ascending order and `desc` for descending order.

        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        before : typing.Optional[str]
            A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, starting with obj_foo, your subsequent call can include before=obj_foo in order to fetch the previous page of the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListRunsResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assistants.list_runs(
            thread_id="thread_id",
        )
        """
        _response = self._raw_client.list_runs(
            thread_id, limit=limit, order=order, after=after, before=before, request_options=request_options
        )
        return _response.data

    def create_run(
        self,
        thread_id: str,
        *,
        assistant_id: str,
        include: typing.Optional[
            typing.Union[CreateRunRequestIncludeItem, typing.Sequence[CreateRunRequestIncludeItem]]
        ] = None,
        model: typing.Optional[CreateRunRequestModel] = OMIT,
        reasoning_effort: typing.Optional[ReasoningEffort] = OMIT,
        instructions: typing.Optional[str] = OMIT,
        additional_instructions: typing.Optional[str] = OMIT,
        additional_messages: typing.Optional[typing.Sequence[CreateMessageRequest]] = OMIT,
        tools: typing.Optional[typing.Sequence[CreateRunRequestToolsItem]] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        temperature: typing.Optional[float] = OMIT,
        top_p: typing.Optional[float] = OMIT,
        stream: typing.Optional[bool] = OMIT,
        max_prompt_tokens: typing.Optional[int] = OMIT,
        max_completion_tokens: typing.Optional[int] = OMIT,
        truncation_strategy: typing.Optional[CreateRunRequestTruncationStrategy] = OMIT,
        tool_choice: typing.Optional[CreateRunRequestToolChoice] = OMIT,
        parallel_tool_calls: typing.Optional[ParallelToolCalls] = OMIT,
        response_format: typing.Optional[CreateRunRequestResponseFormat] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunObject:
        """
        Parameters
        ----------
        thread_id : str
            The ID of the thread to run.

        assistant_id : str
            The ID of the [assistant](/docs/api-reference/assistants) to use to execute this run.

        include : typing.Optional[typing.Union[CreateRunRequestIncludeItem, typing.Sequence[CreateRunRequestIncludeItem]]]
            A list of additional fields to include in the response. Currently the only supported value is `step_details.tool_calls[*].file_search.results[*].content` to fetch the file search result content.

            See the [file search tool documentation](/docs/assistants/tools/file-search#customizing-file-search-settings) for more information.

        model : typing.Optional[CreateRunRequestModel]
            The ID of the [Model](/docs/api-reference/models) to be used to execute this run. If a value is provided here, it will override the model associated with the assistant. If not, the model associated with the assistant will be used.

        reasoning_effort : typing.Optional[ReasoningEffort]

        instructions : typing.Optional[str]
            Overrides the [instructions](/docs/api-reference/assistants/createAssistant) of the assistant. This is useful for modifying the behavior on a per-run basis.

        additional_instructions : typing.Optional[str]
            Appends additional instructions at the end of the instructions for the run. This is useful for modifying the behavior on a per-run basis without overriding other instructions.

        additional_messages : typing.Optional[typing.Sequence[CreateMessageRequest]]
            Adds additional messages to the thread before creating the run.

        tools : typing.Optional[typing.Sequence[CreateRunRequestToolsItem]]
            Override the tools the assistant can use for this run. This is useful for modifying the behavior on a per-run basis.

        metadata : typing.Optional[Metadata]

        temperature : typing.Optional[float]
            What sampling temperature to use, between 0 and 2. Higher values like 0.8 will make the output more random, while lower values like 0.2 will make it more focused and deterministic.

        top_p : typing.Optional[float]
            An alternative to sampling with temperature, called nucleus sampling, where the model considers the results of the tokens with top_p probability mass. So 0.1 means only the tokens comprising the top 10% probability mass are considered.

            We generally recommend altering this or temperature but not both.

        stream : typing.Optional[bool]
            If `true`, returns a stream of events that happen during the Run as server-sent events, terminating when the Run enters a terminal state with a `data: [DONE]` message.

        max_prompt_tokens : typing.Optional[int]
            The maximum number of prompt tokens that may be used over the course of the run. The run will make a best effort to use only the number of prompt tokens specified, across multiple turns of the run. If the run exceeds the number of prompt tokens specified, the run will end with status `incomplete`. See `incomplete_details` for more info.

        max_completion_tokens : typing.Optional[int]
            The maximum number of completion tokens that may be used over the course of the run. The run will make a best effort to use only the number of completion tokens specified, across multiple turns of the run. If the run exceeds the number of completion tokens specified, the run will end with status `incomplete`. See `incomplete_details` for more info.

        truncation_strategy : typing.Optional[CreateRunRequestTruncationStrategy]
            Controls for how a thread will be truncated prior to the run. Use this to control the intial context window of the run.

        tool_choice : typing.Optional[CreateRunRequestToolChoice]
            Controls which (if any) tool is called by the model.
            `none` means the model will not call any tools and instead generates a message.
            `auto` is the default value and means the model can pick between generating a message or calling one or more tools.
            `required` means the model must call one or more tools before responding to the user.
            Specifying a particular tool like `{"type": "file_search"}` or `{"type": "function", "function": {"name": "my_function"}}` forces the model to call that tool.

        parallel_tool_calls : typing.Optional[ParallelToolCalls]

        response_format : typing.Optional[CreateRunRequestResponseFormat]
            Specifies the format that the model must output. Compatible with [GPT-4o](/docs/models#gpt-4o), [GPT-4 Turbo](/docs/models#gpt-4-turbo-and-gpt-4), and all GPT-3.5 Turbo models since `gpt-3.5-turbo-1106`.

            Setting to `{ "type": "json_schema", "json_schema": {...} }` enables Structured Outputs which ensures the model will match your supplied JSON schema. Learn more in the [Structured Outputs guide](/docs/guides/structured-outputs).

            Setting to `{ "type": "json_object" }` enables JSON mode, which ensures the message the model generates is valid JSON.

            **Important:** when using JSON mode, you **must** also instruct the model to produce JSON yourself via a system or user message. Without this, the model may generate an unending stream of whitespace until the generation reaches the token limit, resulting in a long-running and seemingly "stuck" request. Also note that the message content may be partially cut off if `finish_reason="length"`, which indicates the generation exceeded `max_tokens` or the conversation exceeded the max context length.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunObject
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assistants.create_run(
            thread_id="thread_id",
            assistant_id="assistant_id",
        )
        """
        _response = self._raw_client.create_run(
            thread_id,
            assistant_id=assistant_id,
            include=include,
            model=model,
            reasoning_effort=reasoning_effort,
            instructions=instructions,
            additional_instructions=additional_instructions,
            additional_messages=additional_messages,
            tools=tools,
            metadata=metadata,
            temperature=temperature,
            top_p=top_p,
            stream=stream,
            max_prompt_tokens=max_prompt_tokens,
            max_completion_tokens=max_completion_tokens,
            truncation_strategy=truncation_strategy,
            tool_choice=tool_choice,
            parallel_tool_calls=parallel_tool_calls,
            response_format=response_format,
            request_options=request_options,
        )
        return _response.data

    def get_run(
        self, thread_id: str, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RunObject:
        """
        Parameters
        ----------
        thread_id : str
            The ID of the [thread](/docs/api-reference/threads) that was run.

        run_id : str
            The ID of the run to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunObject
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assistants.get_run(
            thread_id="thread_id",
            run_id="run_id",
        )
        """
        _response = self._raw_client.get_run(thread_id, run_id, request_options=request_options)
        return _response.data

    def modify_run(
        self,
        thread_id: str,
        run_id: str,
        *,
        metadata: typing.Optional[Metadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunObject:
        """
        Parameters
        ----------
        thread_id : str
            The ID of the [thread](/docs/api-reference/threads) that was run.

        run_id : str
            The ID of the run to modify.

        metadata : typing.Optional[Metadata]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunObject
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assistants.modify_run(
            thread_id="thread_id",
            run_id="run_id",
        )
        """
        _response = self._raw_client.modify_run(thread_id, run_id, metadata=metadata, request_options=request_options)
        return _response.data

    def cancel_run(
        self, thread_id: str, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RunObject:
        """
        Parameters
        ----------
        thread_id : str
            The ID of the thread to which this run belongs.

        run_id : str
            The ID of the run to cancel.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunObject
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assistants.cancel_run(
            thread_id="thread_id",
            run_id="run_id",
        )
        """
        _response = self._raw_client.cancel_run(thread_id, run_id, request_options=request_options)
        return _response.data

    def list_run_steps(
        self,
        thread_id: str,
        run_id: str,
        *,
        limit: typing.Optional[int] = None,
        order: typing.Optional[ListRunStepsRequestOrder] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        include: typing.Optional[
            typing.Union[ListRunStepsRequestIncludeItem, typing.Sequence[ListRunStepsRequestIncludeItem]]
        ] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListRunStepsResponse:
        """
        Parameters
        ----------
        thread_id : str
            The ID of the thread the run and run steps belong to.

        run_id : str
            The ID of the run the run steps belong to.

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

        order : typing.Optional[ListRunStepsRequestOrder]
            Sort order by the `created_at` timestamp of the objects. `asc` for ascending order and `desc` for descending order.

        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        before : typing.Optional[str]
            A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, starting with obj_foo, your subsequent call can include before=obj_foo in order to fetch the previous page of the list.

        include : typing.Optional[typing.Union[ListRunStepsRequestIncludeItem, typing.Sequence[ListRunStepsRequestIncludeItem]]]
            A list of additional fields to include in the response. Currently the only supported value is `step_details.tool_calls[*].file_search.results[*].content` to fetch the file search result content.

            See the [file search tool documentation](/docs/assistants/tools/file-search#customizing-file-search-settings) for more information.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListRunStepsResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assistants.list_run_steps(
            thread_id="thread_id",
            run_id="run_id",
        )
        """
        _response = self._raw_client.list_run_steps(
            thread_id,
            run_id,
            limit=limit,
            order=order,
            after=after,
            before=before,
            include=include,
            request_options=request_options,
        )
        return _response.data

    def get_run_step(
        self,
        thread_id: str,
        run_id: str,
        step_id: str,
        *,
        include: typing.Optional[
            typing.Union[GetRunStepRequestIncludeItem, typing.Sequence[GetRunStepRequestIncludeItem]]
        ] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunStepObject:
        """
        Parameters
        ----------
        thread_id : str
            The ID of the thread to which the run and run step belongs.

        run_id : str
            The ID of the run to which the run step belongs.

        step_id : str
            The ID of the run step to retrieve.

        include : typing.Optional[typing.Union[GetRunStepRequestIncludeItem, typing.Sequence[GetRunStepRequestIncludeItem]]]
            A list of additional fields to include in the response. Currently the only supported value is `step_details.tool_calls[*].file_search.results[*].content` to fetch the file search result content.

            See the [file search tool documentation](/docs/assistants/tools/file-search#customizing-file-search-settings) for more information.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunStepObject
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assistants.get_run_step(
            thread_id="thread_id",
            run_id="run_id",
            step_id="step_id",
        )
        """
        _response = self._raw_client.get_run_step(
            thread_id, run_id, step_id, include=include, request_options=request_options
        )
        return _response.data

    def submit_tool_ouputs_to_run(
        self,
        thread_id: str,
        run_id: str,
        *,
        tool_outputs: typing.Sequence[SubmitToolOutputsRunRequestToolOutputsItem],
        stream: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunObject:
        """
        Parameters
        ----------
        thread_id : str
            The ID of the [thread](/docs/api-reference/threads) to which this run belongs.

        run_id : str
            The ID of the run that requires the tool output submission.

        tool_outputs : typing.Sequence[SubmitToolOutputsRunRequestToolOutputsItem]
            A list of tools for which the outputs are being submitted.

        stream : typing.Optional[bool]
            If `true`, returns a stream of events that happen during the Run as server-sent events, terminating when the Run enters a terminal state with a `data: [DONE]` message.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunObject
            OK

        Examples
        --------
        from fern.assistants import SubmitToolOutputsRunRequestToolOutputsItem

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assistants.submit_tool_ouputs_to_run(
            thread_id="thread_id",
            run_id="run_id",
            tool_outputs=[SubmitToolOutputsRunRequestToolOutputsItem()],
        )
        """
        _response = self._raw_client.submit_tool_ouputs_to_run(
            thread_id, run_id, tool_outputs=tool_outputs, stream=stream, request_options=request_options
        )
        return _response.data


class AsyncAssistantsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAssistantsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAssistantsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAssistantsClient
        """
        return self._raw_client

    async def list_assistants(
        self,
        *,
        limit: typing.Optional[int] = None,
        order: typing.Optional[ListAssistantsRequestOrder] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListAssistantsResponse:
        """
        Parameters
        ----------
        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

        order : typing.Optional[ListAssistantsRequestOrder]
            Sort order by the `created_at` timestamp of the objects. `asc` for ascending order and `desc` for descending order.

        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        before : typing.Optional[str]
            A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, starting with obj_foo, your subsequent call can include before=obj_foo in order to fetch the previous page of the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListAssistantsResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assistants.list_assistants()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_assistants(
            limit=limit, order=order, after=after, before=before, request_options=request_options
        )
        return _response.data

    async def create_assistant(
        self,
        *,
        model: CreateAssistantRequestModel,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        instructions: typing.Optional[str] = OMIT,
        reasoning_effort: typing.Optional[ReasoningEffort] = OMIT,
        tools: typing.Optional[typing.Sequence[CreateAssistantRequestToolsItem]] = OMIT,
        tool_resources: typing.Optional[CreateAssistantRequestToolResources] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        temperature: typing.Optional[float] = OMIT,
        top_p: typing.Optional[float] = OMIT,
        response_format: typing.Optional[CreateAssistantRequestResponseFormat] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AssistantObject:
        """
        Parameters
        ----------
        model : CreateAssistantRequestModel
            ID of the model to use. You can use the [List models](/docs/api-reference/models/list) API to see all of your available models, or see our [Model overview](/docs/models) for descriptions of them.

        name : typing.Optional[str]
            The name of the assistant. The maximum length is 256 characters.

        description : typing.Optional[str]
            The description of the assistant. The maximum length is 512 characters.

        instructions : typing.Optional[str]
            The system instructions that the assistant uses. The maximum length is 256,000 characters.

        reasoning_effort : typing.Optional[ReasoningEffort]

        tools : typing.Optional[typing.Sequence[CreateAssistantRequestToolsItem]]
            A list of tool enabled on the assistant. There can be a maximum of 128 tools per assistant. Tools can be of types `code_interpreter`, `file_search`, or `function`.

        tool_resources : typing.Optional[CreateAssistantRequestToolResources]
            A set of resources that are used by the assistant's tools. The resources are specific to the type of tool. For example, the `code_interpreter` tool requires a list of file IDs, while the `file_search` tool requires a list of vector store IDs.

        metadata : typing.Optional[Metadata]

        temperature : typing.Optional[float]
            What sampling temperature to use, between 0 and 2. Higher values like 0.8 will make the output more random, while lower values like 0.2 will make it more focused and deterministic.

        top_p : typing.Optional[float]
            An alternative to sampling with temperature, called nucleus sampling, where the model considers the results of the tokens with top_p probability mass. So 0.1 means only the tokens comprising the top 10% probability mass are considered.

            We generally recommend altering this or temperature but not both.

        response_format : typing.Optional[CreateAssistantRequestResponseFormat]
            Specifies the format that the model must output. Compatible with [GPT-4o](/docs/models#gpt-4o), [GPT-4 Turbo](/docs/models#gpt-4-turbo-and-gpt-4), and all GPT-3.5 Turbo models since `gpt-3.5-turbo-1106`.

            Setting to `{ "type": "json_schema", "json_schema": {...} }` enables Structured Outputs which ensures the model will match your supplied JSON schema. Learn more in the [Structured Outputs guide](/docs/guides/structured-outputs).

            Setting to `{ "type": "json_object" }` enables JSON mode, which ensures the message the model generates is valid JSON.

            **Important:** when using JSON mode, you **must** also instruct the model to produce JSON yourself via a system or user message. Without this, the model may generate an unending stream of whitespace until the generation reaches the token limit, resulting in a long-running and seemingly "stuck" request. Also note that the message content may be partially cut off if `finish_reason="length"`, which indicates the generation exceeded `max_tokens` or the conversation exceeded the max context length.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssistantObject
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assistants.create_assistant(
                model="o3-mini",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_assistant(
            model=model,
            name=name,
            description=description,
            instructions=instructions,
            reasoning_effort=reasoning_effort,
            tools=tools,
            tool_resources=tool_resources,
            metadata=metadata,
            temperature=temperature,
            top_p=top_p,
            response_format=response_format,
            request_options=request_options,
        )
        return _response.data

    async def get_assistant(
        self, assistant_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AssistantObject:
        """
        Parameters
        ----------
        assistant_id : str
            The ID of the assistant to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssistantObject
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assistants.get_assistant(
                assistant_id="assistant_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_assistant(assistant_id, request_options=request_options)
        return _response.data

    async def modify_assistant(
        self,
        assistant_id: str,
        *,
        model: typing.Optional[ModifyAssistantRequestModel] = OMIT,
        reasoning_effort: typing.Optional[ReasoningEffort] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        instructions: typing.Optional[str] = OMIT,
        tools: typing.Optional[typing.Sequence[ModifyAssistantRequestToolsItem]] = OMIT,
        tool_resources: typing.Optional[ModifyAssistantRequestToolResources] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        temperature: typing.Optional[float] = OMIT,
        top_p: typing.Optional[float] = OMIT,
        response_format: typing.Optional[ModifyAssistantRequestResponseFormat] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AssistantObject:
        """
        Parameters
        ----------
        assistant_id : str
            The ID of the assistant to modify.

        model : typing.Optional[ModifyAssistantRequestModel]
            ID of the model to use. You can use the [List models](/docs/api-reference/models/list) API to see all of your available models, or see our [Model overview](/docs/models) for descriptions of them.

        reasoning_effort : typing.Optional[ReasoningEffort]

        name : typing.Optional[str]
            The name of the assistant. The maximum length is 256 characters.

        description : typing.Optional[str]
            The description of the assistant. The maximum length is 512 characters.

        instructions : typing.Optional[str]
            The system instructions that the assistant uses. The maximum length is 256,000 characters.

        tools : typing.Optional[typing.Sequence[ModifyAssistantRequestToolsItem]]
            A list of tool enabled on the assistant. There can be a maximum of 128 tools per assistant. Tools can be of types `code_interpreter`, `file_search`, or `function`.

        tool_resources : typing.Optional[ModifyAssistantRequestToolResources]
            A set of resources that are used by the assistant's tools. The resources are specific to the type of tool. For example, the `code_interpreter` tool requires a list of file IDs, while the `file_search` tool requires a list of vector store IDs.

        metadata : typing.Optional[Metadata]

        temperature : typing.Optional[float]
            What sampling temperature to use, between 0 and 2. Higher values like 0.8 will make the output more random, while lower values like 0.2 will make it more focused and deterministic.

        top_p : typing.Optional[float]
            An alternative to sampling with temperature, called nucleus sampling, where the model considers the results of the tokens with top_p probability mass. So 0.1 means only the tokens comprising the top 10% probability mass are considered.

            We generally recommend altering this or temperature but not both.

        response_format : typing.Optional[ModifyAssistantRequestResponseFormat]
            Specifies the format that the model must output. Compatible with [GPT-4o](/docs/models#gpt-4o), [GPT-4 Turbo](/docs/models#gpt-4-turbo-and-gpt-4), and all GPT-3.5 Turbo models since `gpt-3.5-turbo-1106`.

            Setting to `{ "type": "json_schema", "json_schema": {...} }` enables Structured Outputs which ensures the model will match your supplied JSON schema. Learn more in the [Structured Outputs guide](/docs/guides/structured-outputs).

            Setting to `{ "type": "json_object" }` enables JSON mode, which ensures the message the model generates is valid JSON.

            **Important:** when using JSON mode, you **must** also instruct the model to produce JSON yourself via a system or user message. Without this, the model may generate an unending stream of whitespace until the generation reaches the token limit, resulting in a long-running and seemingly "stuck" request. Also note that the message content may be partially cut off if `finish_reason="length"`, which indicates the generation exceeded `max_tokens` or the conversation exceeded the max context length.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssistantObject
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assistants.modify_assistant(
                assistant_id="assistant_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.modify_assistant(
            assistant_id,
            model=model,
            reasoning_effort=reasoning_effort,
            name=name,
            description=description,
            instructions=instructions,
            tools=tools,
            tool_resources=tool_resources,
            metadata=metadata,
            temperature=temperature,
            top_p=top_p,
            response_format=response_format,
            request_options=request_options,
        )
        return _response.data

    async def delete_assistant(
        self, assistant_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteAssistantResponse:
        """
        Parameters
        ----------
        assistant_id : str
            The ID of the assistant to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteAssistantResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assistants.delete_assistant(
                assistant_id="assistant_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_assistant(assistant_id, request_options=request_options)
        return _response.data

    async def create_thread(
        self,
        *,
        messages: typing.Optional[typing.Sequence[CreateMessageRequest]] = OMIT,
        tool_resources: typing.Optional[CreateThreadRequestToolResources] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ThreadObject:
        """
        Parameters
        ----------
        messages : typing.Optional[typing.Sequence[CreateMessageRequest]]
            A list of [messages](/docs/api-reference/messages) to start the thread with.

        tool_resources : typing.Optional[CreateThreadRequestToolResources]
            A set of resources that are made available to the assistant's tools in this thread. The resources are specific to the type of tool. For example, the `code_interpreter` tool requires a list of file IDs, while the `file_search` tool requires a list of vector store IDs.

        metadata : typing.Optional[Metadata]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ThreadObject
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assistants.create_thread()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_thread(
            messages=messages, tool_resources=tool_resources, metadata=metadata, request_options=request_options
        )
        return _response.data

    async def create_thread_and_run(
        self,
        *,
        assistant_id: str,
        thread: typing.Optional[CreateThreadRequest] = OMIT,
        model: typing.Optional[CreateThreadAndRunRequestModel] = OMIT,
        instructions: typing.Optional[str] = OMIT,
        tools: typing.Optional[typing.Sequence[CreateThreadAndRunRequestToolsItem]] = OMIT,
        tool_resources: typing.Optional[CreateThreadAndRunRequestToolResources] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        temperature: typing.Optional[float] = OMIT,
        top_p: typing.Optional[float] = OMIT,
        stream: typing.Optional[bool] = OMIT,
        max_prompt_tokens: typing.Optional[int] = OMIT,
        max_completion_tokens: typing.Optional[int] = OMIT,
        truncation_strategy: typing.Optional[CreateThreadAndRunRequestTruncationStrategy] = OMIT,
        tool_choice: typing.Optional[CreateThreadAndRunRequestToolChoice] = OMIT,
        parallel_tool_calls: typing.Optional[ParallelToolCalls] = OMIT,
        response_format: typing.Optional[CreateThreadAndRunRequestResponseFormat] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunObject:
        """
        Parameters
        ----------
        assistant_id : str
            The ID of the [assistant](/docs/api-reference/assistants) to use to execute this run.

        thread : typing.Optional[CreateThreadRequest]

        model : typing.Optional[CreateThreadAndRunRequestModel]
            The ID of the [Model](/docs/api-reference/models) to be used to execute this run. If a value is provided here, it will override the model associated with the assistant. If not, the model associated with the assistant will be used.

        instructions : typing.Optional[str]
            Override the default system message of the assistant. This is useful for modifying the behavior on a per-run basis.

        tools : typing.Optional[typing.Sequence[CreateThreadAndRunRequestToolsItem]]
            Override the tools the assistant can use for this run. This is useful for modifying the behavior on a per-run basis.

        tool_resources : typing.Optional[CreateThreadAndRunRequestToolResources]
            A set of resources that are used by the assistant's tools. The resources are specific to the type of tool. For example, the `code_interpreter` tool requires a list of file IDs, while the `file_search` tool requires a list of vector store IDs.

        metadata : typing.Optional[Metadata]

        temperature : typing.Optional[float]
            What sampling temperature to use, between 0 and 2. Higher values like 0.8 will make the output more random, while lower values like 0.2 will make it more focused and deterministic.

        top_p : typing.Optional[float]
            An alternative to sampling with temperature, called nucleus sampling, where the model considers the results of the tokens with top_p probability mass. So 0.1 means only the tokens comprising the top 10% probability mass are considered.

            We generally recommend altering this or temperature but not both.

        stream : typing.Optional[bool]
            If `true`, returns a stream of events that happen during the Run as server-sent events, terminating when the Run enters a terminal state with a `data: [DONE]` message.

        max_prompt_tokens : typing.Optional[int]
            The maximum number of prompt tokens that may be used over the course of the run. The run will make a best effort to use only the number of prompt tokens specified, across multiple turns of the run. If the run exceeds the number of prompt tokens specified, the run will end with status `incomplete`. See `incomplete_details` for more info.

        max_completion_tokens : typing.Optional[int]
            The maximum number of completion tokens that may be used over the course of the run. The run will make a best effort to use only the number of completion tokens specified, across multiple turns of the run. If the run exceeds the number of completion tokens specified, the run will end with status `incomplete`. See `incomplete_details` for more info.

        truncation_strategy : typing.Optional[CreateThreadAndRunRequestTruncationStrategy]
            Controls for how a thread will be truncated prior to the run. Use this to control the intial context window of the run.

        tool_choice : typing.Optional[CreateThreadAndRunRequestToolChoice]
            Controls which (if any) tool is called by the model.
            `none` means the model will not call any tools and instead generates a message.
            `auto` is the default value and means the model can pick between generating a message or calling one or more tools.
            `required` means the model must call one or more tools before responding to the user.
            Specifying a particular tool like `{"type": "file_search"}` or `{"type": "function", "function": {"name": "my_function"}}` forces the model to call that tool.

        parallel_tool_calls : typing.Optional[ParallelToolCalls]

        response_format : typing.Optional[CreateThreadAndRunRequestResponseFormat]
            Specifies the format that the model must output. Compatible with [GPT-4o](/docs/models#gpt-4o), [GPT-4 Turbo](/docs/models#gpt-4-turbo-and-gpt-4), and all GPT-3.5 Turbo models since `gpt-3.5-turbo-1106`.

            Setting to `{ "type": "json_schema", "json_schema": {...} }` enables Structured Outputs which ensures the model will match your supplied JSON schema. Learn more in the [Structured Outputs guide](/docs/guides/structured-outputs).

            Setting to `{ "type": "json_object" }` enables JSON mode, which ensures the message the model generates is valid JSON.

            **Important:** when using JSON mode, you **must** also instruct the model to produce JSON yourself via a system or user message. Without this, the model may generate an unending stream of whitespace until the generation reaches the token limit, resulting in a long-running and seemingly "stuck" request. Also note that the message content may be partially cut off if `finish_reason="length"`, which indicates the generation exceeded `max_tokens` or the conversation exceeded the max context length.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunObject
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assistants.create_thread_and_run(
                assistant_id="assistant_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_thread_and_run(
            assistant_id=assistant_id,
            thread=thread,
            model=model,
            instructions=instructions,
            tools=tools,
            tool_resources=tool_resources,
            metadata=metadata,
            temperature=temperature,
            top_p=top_p,
            stream=stream,
            max_prompt_tokens=max_prompt_tokens,
            max_completion_tokens=max_completion_tokens,
            truncation_strategy=truncation_strategy,
            tool_choice=tool_choice,
            parallel_tool_calls=parallel_tool_calls,
            response_format=response_format,
            request_options=request_options,
        )
        return _response.data

    async def get_thread(
        self, thread_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ThreadObject:
        """
        Parameters
        ----------
        thread_id : str
            The ID of the thread to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ThreadObject
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assistants.get_thread(
                thread_id="thread_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_thread(thread_id, request_options=request_options)
        return _response.data

    async def modify_thread(
        self,
        thread_id: str,
        *,
        tool_resources: typing.Optional[ModifyThreadRequestToolResources] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ThreadObject:
        """
        Parameters
        ----------
        thread_id : str
            The ID of the thread to modify. Only the `metadata` can be modified.

        tool_resources : typing.Optional[ModifyThreadRequestToolResources]
            A set of resources that are made available to the assistant's tools in this thread. The resources are specific to the type of tool. For example, the `code_interpreter` tool requires a list of file IDs, while the `file_search` tool requires a list of vector store IDs.

        metadata : typing.Optional[Metadata]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ThreadObject
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assistants.modify_thread(
                thread_id="thread_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.modify_thread(
            thread_id, tool_resources=tool_resources, metadata=metadata, request_options=request_options
        )
        return _response.data

    async def delete_thread(
        self, thread_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteThreadResponse:
        """
        Parameters
        ----------
        thread_id : str
            The ID of the thread to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteThreadResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assistants.delete_thread(
                thread_id="thread_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_thread(thread_id, request_options=request_options)
        return _response.data

    async def list_messages(
        self,
        thread_id: str,
        *,
        limit: typing.Optional[int] = None,
        order: typing.Optional[ListMessagesRequestOrder] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        run_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListMessagesResponse:
        """
        Parameters
        ----------
        thread_id : str
            The ID of the [thread](/docs/api-reference/threads) the messages belong to.

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

        order : typing.Optional[ListMessagesRequestOrder]
            Sort order by the `created_at` timestamp of the objects. `asc` for ascending order and `desc` for descending order.

        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        before : typing.Optional[str]
            A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, starting with obj_foo, your subsequent call can include before=obj_foo in order to fetch the previous page of the list.

        run_id : typing.Optional[str]
            Filter messages by the run ID that generated them.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListMessagesResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assistants.list_messages(
                thread_id="thread_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_messages(
            thread_id,
            limit=limit,
            order=order,
            after=after,
            before=before,
            run_id=run_id,
            request_options=request_options,
        )
        return _response.data

    async def create_message(
        self,
        thread_id: str,
        *,
        role: CreateMessageRequestRole,
        content: CreateMessageRequestContent,
        attachments: typing.Optional[typing.Sequence[CreateMessageRequestAttachmentsItem]] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MessageObject:
        """
        Parameters
        ----------
        thread_id : str
            The ID of the [thread](/docs/api-reference/threads) to create a message for.

        role : CreateMessageRequestRole
            The role of the entity that is creating the message. Allowed values include:
            - `user`: Indicates the message is sent by an actual user and should be used in most cases to represent user-generated messages.
            - `assistant`: Indicates the message is generated by the assistant. Use this value to insert messages from the assistant into the conversation.

        content : CreateMessageRequestContent

        attachments : typing.Optional[typing.Sequence[CreateMessageRequestAttachmentsItem]]
            A list of files attached to the message, and the tools they should be added to.

        metadata : typing.Optional[Metadata]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MessageObject
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, CreateMessageRequestRole

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assistants.create_message(
                thread_id="thread_id",
                role=CreateMessageRequestRole.USER,
                content="content",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_message(
            thread_id,
            role=role,
            content=content,
            attachments=attachments,
            metadata=metadata,
            request_options=request_options,
        )
        return _response.data

    async def get_message(
        self, thread_id: str, message_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MessageObject:
        """
        Parameters
        ----------
        thread_id : str
            The ID of the [thread](/docs/api-reference/threads) to which this message belongs.

        message_id : str
            The ID of the message to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MessageObject
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assistants.get_message(
                thread_id="thread_id",
                message_id="message_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_message(thread_id, message_id, request_options=request_options)
        return _response.data

    async def modify_message(
        self,
        thread_id: str,
        message_id: str,
        *,
        metadata: typing.Optional[Metadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MessageObject:
        """
        Parameters
        ----------
        thread_id : str
            The ID of the thread to which this message belongs.

        message_id : str
            The ID of the message to modify.

        metadata : typing.Optional[Metadata]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MessageObject
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assistants.modify_message(
                thread_id="thread_id",
                message_id="message_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.modify_message(
            thread_id, message_id, metadata=metadata, request_options=request_options
        )
        return _response.data

    async def delete_message(
        self, thread_id: str, message_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteMessageResponse:
        """
        Parameters
        ----------
        thread_id : str
            The ID of the thread to which this message belongs.

        message_id : str
            The ID of the message to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteMessageResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assistants.delete_message(
                thread_id="thread_id",
                message_id="message_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_message(thread_id, message_id, request_options=request_options)
        return _response.data

    async def list_runs(
        self,
        thread_id: str,
        *,
        limit: typing.Optional[int] = None,
        order: typing.Optional[ListRunsRequestOrder] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListRunsResponse:
        """
        Parameters
        ----------
        thread_id : str
            The ID of the thread the run belongs to.

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

        order : typing.Optional[ListRunsRequestOrder]
            Sort order by the `created_at` timestamp of the objects. `asc` for ascending order and `desc` for descending order.

        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        before : typing.Optional[str]
            A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, starting with obj_foo, your subsequent call can include before=obj_foo in order to fetch the previous page of the list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListRunsResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assistants.list_runs(
                thread_id="thread_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_runs(
            thread_id, limit=limit, order=order, after=after, before=before, request_options=request_options
        )
        return _response.data

    async def create_run(
        self,
        thread_id: str,
        *,
        assistant_id: str,
        include: typing.Optional[
            typing.Union[CreateRunRequestIncludeItem, typing.Sequence[CreateRunRequestIncludeItem]]
        ] = None,
        model: typing.Optional[CreateRunRequestModel] = OMIT,
        reasoning_effort: typing.Optional[ReasoningEffort] = OMIT,
        instructions: typing.Optional[str] = OMIT,
        additional_instructions: typing.Optional[str] = OMIT,
        additional_messages: typing.Optional[typing.Sequence[CreateMessageRequest]] = OMIT,
        tools: typing.Optional[typing.Sequence[CreateRunRequestToolsItem]] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        temperature: typing.Optional[float] = OMIT,
        top_p: typing.Optional[float] = OMIT,
        stream: typing.Optional[bool] = OMIT,
        max_prompt_tokens: typing.Optional[int] = OMIT,
        max_completion_tokens: typing.Optional[int] = OMIT,
        truncation_strategy: typing.Optional[CreateRunRequestTruncationStrategy] = OMIT,
        tool_choice: typing.Optional[CreateRunRequestToolChoice] = OMIT,
        parallel_tool_calls: typing.Optional[ParallelToolCalls] = OMIT,
        response_format: typing.Optional[CreateRunRequestResponseFormat] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunObject:
        """
        Parameters
        ----------
        thread_id : str
            The ID of the thread to run.

        assistant_id : str
            The ID of the [assistant](/docs/api-reference/assistants) to use to execute this run.

        include : typing.Optional[typing.Union[CreateRunRequestIncludeItem, typing.Sequence[CreateRunRequestIncludeItem]]]
            A list of additional fields to include in the response. Currently the only supported value is `step_details.tool_calls[*].file_search.results[*].content` to fetch the file search result content.

            See the [file search tool documentation](/docs/assistants/tools/file-search#customizing-file-search-settings) for more information.

        model : typing.Optional[CreateRunRequestModel]
            The ID of the [Model](/docs/api-reference/models) to be used to execute this run. If a value is provided here, it will override the model associated with the assistant. If not, the model associated with the assistant will be used.

        reasoning_effort : typing.Optional[ReasoningEffort]

        instructions : typing.Optional[str]
            Overrides the [instructions](/docs/api-reference/assistants/createAssistant) of the assistant. This is useful for modifying the behavior on a per-run basis.

        additional_instructions : typing.Optional[str]
            Appends additional instructions at the end of the instructions for the run. This is useful for modifying the behavior on a per-run basis without overriding other instructions.

        additional_messages : typing.Optional[typing.Sequence[CreateMessageRequest]]
            Adds additional messages to the thread before creating the run.

        tools : typing.Optional[typing.Sequence[CreateRunRequestToolsItem]]
            Override the tools the assistant can use for this run. This is useful for modifying the behavior on a per-run basis.

        metadata : typing.Optional[Metadata]

        temperature : typing.Optional[float]
            What sampling temperature to use, between 0 and 2. Higher values like 0.8 will make the output more random, while lower values like 0.2 will make it more focused and deterministic.

        top_p : typing.Optional[float]
            An alternative to sampling with temperature, called nucleus sampling, where the model considers the results of the tokens with top_p probability mass. So 0.1 means only the tokens comprising the top 10% probability mass are considered.

            We generally recommend altering this or temperature but not both.

        stream : typing.Optional[bool]
            If `true`, returns a stream of events that happen during the Run as server-sent events, terminating when the Run enters a terminal state with a `data: [DONE]` message.

        max_prompt_tokens : typing.Optional[int]
            The maximum number of prompt tokens that may be used over the course of the run. The run will make a best effort to use only the number of prompt tokens specified, across multiple turns of the run. If the run exceeds the number of prompt tokens specified, the run will end with status `incomplete`. See `incomplete_details` for more info.

        max_completion_tokens : typing.Optional[int]
            The maximum number of completion tokens that may be used over the course of the run. The run will make a best effort to use only the number of completion tokens specified, across multiple turns of the run. If the run exceeds the number of completion tokens specified, the run will end with status `incomplete`. See `incomplete_details` for more info.

        truncation_strategy : typing.Optional[CreateRunRequestTruncationStrategy]
            Controls for how a thread will be truncated prior to the run. Use this to control the intial context window of the run.

        tool_choice : typing.Optional[CreateRunRequestToolChoice]
            Controls which (if any) tool is called by the model.
            `none` means the model will not call any tools and instead generates a message.
            `auto` is the default value and means the model can pick between generating a message or calling one or more tools.
            `required` means the model must call one or more tools before responding to the user.
            Specifying a particular tool like `{"type": "file_search"}` or `{"type": "function", "function": {"name": "my_function"}}` forces the model to call that tool.

        parallel_tool_calls : typing.Optional[ParallelToolCalls]

        response_format : typing.Optional[CreateRunRequestResponseFormat]
            Specifies the format that the model must output. Compatible with [GPT-4o](/docs/models#gpt-4o), [GPT-4 Turbo](/docs/models#gpt-4-turbo-and-gpt-4), and all GPT-3.5 Turbo models since `gpt-3.5-turbo-1106`.

            Setting to `{ "type": "json_schema", "json_schema": {...} }` enables Structured Outputs which ensures the model will match your supplied JSON schema. Learn more in the [Structured Outputs guide](/docs/guides/structured-outputs).

            Setting to `{ "type": "json_object" }` enables JSON mode, which ensures the message the model generates is valid JSON.

            **Important:** when using JSON mode, you **must** also instruct the model to produce JSON yourself via a system or user message. Without this, the model may generate an unending stream of whitespace until the generation reaches the token limit, resulting in a long-running and seemingly "stuck" request. Also note that the message content may be partially cut off if `finish_reason="length"`, which indicates the generation exceeded `max_tokens` or the conversation exceeded the max context length.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunObject
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assistants.create_run(
                thread_id="thread_id",
                assistant_id="assistant_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_run(
            thread_id,
            assistant_id=assistant_id,
            include=include,
            model=model,
            reasoning_effort=reasoning_effort,
            instructions=instructions,
            additional_instructions=additional_instructions,
            additional_messages=additional_messages,
            tools=tools,
            metadata=metadata,
            temperature=temperature,
            top_p=top_p,
            stream=stream,
            max_prompt_tokens=max_prompt_tokens,
            max_completion_tokens=max_completion_tokens,
            truncation_strategy=truncation_strategy,
            tool_choice=tool_choice,
            parallel_tool_calls=parallel_tool_calls,
            response_format=response_format,
            request_options=request_options,
        )
        return _response.data

    async def get_run(
        self, thread_id: str, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RunObject:
        """
        Parameters
        ----------
        thread_id : str
            The ID of the [thread](/docs/api-reference/threads) that was run.

        run_id : str
            The ID of the run to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunObject
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assistants.get_run(
                thread_id="thread_id",
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_run(thread_id, run_id, request_options=request_options)
        return _response.data

    async def modify_run(
        self,
        thread_id: str,
        run_id: str,
        *,
        metadata: typing.Optional[Metadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunObject:
        """
        Parameters
        ----------
        thread_id : str
            The ID of the [thread](/docs/api-reference/threads) that was run.

        run_id : str
            The ID of the run to modify.

        metadata : typing.Optional[Metadata]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunObject
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assistants.modify_run(
                thread_id="thread_id",
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.modify_run(
            thread_id, run_id, metadata=metadata, request_options=request_options
        )
        return _response.data

    async def cancel_run(
        self, thread_id: str, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RunObject:
        """
        Parameters
        ----------
        thread_id : str
            The ID of the thread to which this run belongs.

        run_id : str
            The ID of the run to cancel.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunObject
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assistants.cancel_run(
                thread_id="thread_id",
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_run(thread_id, run_id, request_options=request_options)
        return _response.data

    async def list_run_steps(
        self,
        thread_id: str,
        run_id: str,
        *,
        limit: typing.Optional[int] = None,
        order: typing.Optional[ListRunStepsRequestOrder] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        include: typing.Optional[
            typing.Union[ListRunStepsRequestIncludeItem, typing.Sequence[ListRunStepsRequestIncludeItem]]
        ] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListRunStepsResponse:
        """
        Parameters
        ----------
        thread_id : str
            The ID of the thread the run and run steps belong to.

        run_id : str
            The ID of the run the run steps belong to.

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

        order : typing.Optional[ListRunStepsRequestOrder]
            Sort order by the `created_at` timestamp of the objects. `asc` for ascending order and `desc` for descending order.

        after : typing.Optional[str]
            A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.

        before : typing.Optional[str]
            A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, starting with obj_foo, your subsequent call can include before=obj_foo in order to fetch the previous page of the list.

        include : typing.Optional[typing.Union[ListRunStepsRequestIncludeItem, typing.Sequence[ListRunStepsRequestIncludeItem]]]
            A list of additional fields to include in the response. Currently the only supported value is `step_details.tool_calls[*].file_search.results[*].content` to fetch the file search result content.

            See the [file search tool documentation](/docs/assistants/tools/file-search#customizing-file-search-settings) for more information.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListRunStepsResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assistants.list_run_steps(
                thread_id="thread_id",
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_run_steps(
            thread_id,
            run_id,
            limit=limit,
            order=order,
            after=after,
            before=before,
            include=include,
            request_options=request_options,
        )
        return _response.data

    async def get_run_step(
        self,
        thread_id: str,
        run_id: str,
        step_id: str,
        *,
        include: typing.Optional[
            typing.Union[GetRunStepRequestIncludeItem, typing.Sequence[GetRunStepRequestIncludeItem]]
        ] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunStepObject:
        """
        Parameters
        ----------
        thread_id : str
            The ID of the thread to which the run and run step belongs.

        run_id : str
            The ID of the run to which the run step belongs.

        step_id : str
            The ID of the run step to retrieve.

        include : typing.Optional[typing.Union[GetRunStepRequestIncludeItem, typing.Sequence[GetRunStepRequestIncludeItem]]]
            A list of additional fields to include in the response. Currently the only supported value is `step_details.tool_calls[*].file_search.results[*].content` to fetch the file search result content.

            See the [file search tool documentation](/docs/assistants/tools/file-search#customizing-file-search-settings) for more information.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunStepObject
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assistants.get_run_step(
                thread_id="thread_id",
                run_id="run_id",
                step_id="step_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_run_step(
            thread_id, run_id, step_id, include=include, request_options=request_options
        )
        return _response.data

    async def submit_tool_ouputs_to_run(
        self,
        thread_id: str,
        run_id: str,
        *,
        tool_outputs: typing.Sequence[SubmitToolOutputsRunRequestToolOutputsItem],
        stream: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunObject:
        """
        Parameters
        ----------
        thread_id : str
            The ID of the [thread](/docs/api-reference/threads) to which this run belongs.

        run_id : str
            The ID of the run that requires the tool output submission.

        tool_outputs : typing.Sequence[SubmitToolOutputsRunRequestToolOutputsItem]
            A list of tools for which the outputs are being submitted.

        stream : typing.Optional[bool]
            If `true`, returns a stream of events that happen during the Run as server-sent events, terminating when the Run enters a terminal state with a `data: [DONE]` message.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunObject
            OK

        Examples
        --------
        import asyncio

        from fern.assistants import SubmitToolOutputsRunRequestToolOutputsItem

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assistants.submit_tool_ouputs_to_run(
                thread_id="thread_id",
                run_id="run_id",
                tool_outputs=[SubmitToolOutputsRunRequestToolOutputsItem()],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.submit_tool_ouputs_to_run(
            thread_id, run_id, tool_outputs=tool_outputs, stream=stream, request_options=request_options
        )
        return _response.data
