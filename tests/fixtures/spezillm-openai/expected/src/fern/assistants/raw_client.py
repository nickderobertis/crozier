

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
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
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawAssistantsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_assistants(
        self,
        *,
        limit: typing.Optional[int] = None,
        order: typing.Optional[ListAssistantsRequestOrder] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ListAssistantsResponse]:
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
        HttpResponse[ListAssistantsResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "assistants",
            method="GET",
            params={
                "limit": limit,
                "order": order,
                "after": after,
                "before": before,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListAssistantsResponse,
                    parse_obj_as(
                        type_=ListAssistantsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[AssistantObject]:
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
        HttpResponse[AssistantObject]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "assistants",
            method="POST",
            json={
                "model": convert_and_respect_annotation_metadata(
                    object_=model, annotation=CreateAssistantRequestModel, direction="write"
                ),
                "name": name,
                "description": description,
                "instructions": instructions,
                "reasoning_effort": reasoning_effort,
                "tools": convert_and_respect_annotation_metadata(
                    object_=tools, annotation=typing.Sequence[CreateAssistantRequestToolsItem], direction="write"
                ),
                "tool_resources": convert_and_respect_annotation_metadata(
                    object_=tool_resources,
                    annotation=typing.Optional[CreateAssistantRequestToolResources],
                    direction="write",
                ),
                "metadata": metadata,
                "temperature": temperature,
                "top_p": top_p,
                "response_format": convert_and_respect_annotation_metadata(
                    object_=response_format,
                    annotation=typing.Optional[CreateAssistantRequestResponseFormat],
                    direction="write",
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AssistantObject,
                    parse_obj_as(
                        type_=AssistantObject,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_assistant(
        self, assistant_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[AssistantObject]:
        """
        Parameters
        ----------
        assistant_id : str
            The ID of the assistant to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AssistantObject]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"assistants/{encode_path_param(assistant_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AssistantObject,
                    parse_obj_as(
                        type_=AssistantObject,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[AssistantObject]:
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
        HttpResponse[AssistantObject]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"assistants/{encode_path_param(assistant_id)}",
            method="POST",
            json={
                "model": convert_and_respect_annotation_metadata(
                    object_=model, annotation=ModifyAssistantRequestModel, direction="write"
                ),
                "reasoning_effort": reasoning_effort,
                "name": name,
                "description": description,
                "instructions": instructions,
                "tools": convert_and_respect_annotation_metadata(
                    object_=tools, annotation=typing.Sequence[ModifyAssistantRequestToolsItem], direction="write"
                ),
                "tool_resources": convert_and_respect_annotation_metadata(
                    object_=tool_resources,
                    annotation=typing.Optional[ModifyAssistantRequestToolResources],
                    direction="write",
                ),
                "metadata": metadata,
                "temperature": temperature,
                "top_p": top_p,
                "response_format": convert_and_respect_annotation_metadata(
                    object_=response_format,
                    annotation=typing.Optional[ModifyAssistantRequestResponseFormat],
                    direction="write",
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AssistantObject,
                    parse_obj_as(
                        type_=AssistantObject,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_assistant(
        self, assistant_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DeleteAssistantResponse]:
        """
        Parameters
        ----------
        assistant_id : str
            The ID of the assistant to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DeleteAssistantResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"assistants/{encode_path_param(assistant_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteAssistantResponse,
                    parse_obj_as(
                        type_=DeleteAssistantResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def create_thread(
        self,
        *,
        messages: typing.Optional[typing.Sequence[CreateMessageRequest]] = OMIT,
        tool_resources: typing.Optional[CreateThreadRequestToolResources] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ThreadObject]:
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
        HttpResponse[ThreadObject]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "threads",
            method="POST",
            json={
                "messages": convert_and_respect_annotation_metadata(
                    object_=messages, annotation=typing.Sequence[CreateMessageRequest], direction="write"
                ),
                "tool_resources": convert_and_respect_annotation_metadata(
                    object_=tool_resources,
                    annotation=typing.Optional[CreateThreadRequestToolResources],
                    direction="write",
                ),
                "metadata": metadata,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ThreadObject,
                    parse_obj_as(
                        type_=ThreadObject,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[RunObject]:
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
        HttpResponse[RunObject]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "threads/runs",
            method="POST",
            json={
                "assistant_id": assistant_id,
                "thread": convert_and_respect_annotation_metadata(
                    object_=thread, annotation=CreateThreadRequest, direction="write"
                ),
                "model": convert_and_respect_annotation_metadata(
                    object_=model, annotation=typing.Optional[CreateThreadAndRunRequestModel], direction="write"
                ),
                "instructions": instructions,
                "tools": convert_and_respect_annotation_metadata(
                    object_=tools,
                    annotation=typing.Optional[typing.Sequence[CreateThreadAndRunRequestToolsItem]],
                    direction="write",
                ),
                "tool_resources": convert_and_respect_annotation_metadata(
                    object_=tool_resources,
                    annotation=typing.Optional[CreateThreadAndRunRequestToolResources],
                    direction="write",
                ),
                "metadata": metadata,
                "temperature": temperature,
                "top_p": top_p,
                "stream": stream,
                "max_prompt_tokens": max_prompt_tokens,
                "max_completion_tokens": max_completion_tokens,
                "truncation_strategy": convert_and_respect_annotation_metadata(
                    object_=truncation_strategy,
                    annotation=typing.Optional[CreateThreadAndRunRequestTruncationStrategy],
                    direction="write",
                ),
                "tool_choice": convert_and_respect_annotation_metadata(
                    object_=tool_choice,
                    annotation=typing.Optional[CreateThreadAndRunRequestToolChoice],
                    direction="write",
                ),
                "parallel_tool_calls": parallel_tool_calls,
                "response_format": convert_and_respect_annotation_metadata(
                    object_=response_format,
                    annotation=typing.Optional[CreateThreadAndRunRequestResponseFormat],
                    direction="write",
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunObject,
                    parse_obj_as(
                        type_=RunObject,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_thread(
        self, thread_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ThreadObject]:
        """
        Parameters
        ----------
        thread_id : str
            The ID of the thread to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ThreadObject]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"threads/{encode_path_param(thread_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ThreadObject,
                    parse_obj_as(
                        type_=ThreadObject,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def modify_thread(
        self,
        thread_id: str,
        *,
        tool_resources: typing.Optional[ModifyThreadRequestToolResources] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ThreadObject]:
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
        HttpResponse[ThreadObject]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"threads/{encode_path_param(thread_id)}",
            method="POST",
            json={
                "tool_resources": convert_and_respect_annotation_metadata(
                    object_=tool_resources,
                    annotation=typing.Optional[ModifyThreadRequestToolResources],
                    direction="write",
                ),
                "metadata": metadata,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ThreadObject,
                    parse_obj_as(
                        type_=ThreadObject,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_thread(
        self, thread_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DeleteThreadResponse]:
        """
        Parameters
        ----------
        thread_id : str
            The ID of the thread to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DeleteThreadResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"threads/{encode_path_param(thread_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteThreadResponse,
                    parse_obj_as(
                        type_=DeleteThreadResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[ListMessagesResponse]:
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
        HttpResponse[ListMessagesResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"threads/{encode_path_param(thread_id)}/messages",
            method="GET",
            params={
                "limit": limit,
                "order": order,
                "after": after,
                "before": before,
                "run_id": run_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListMessagesResponse,
                    parse_obj_as(
                        type_=ListMessagesResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def create_message(
        self,
        thread_id: str,
        *,
        role: CreateMessageRequestRole,
        content: CreateMessageRequestContent,
        attachments: typing.Optional[typing.Sequence[CreateMessageRequestAttachmentsItem]] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[MessageObject]:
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
        HttpResponse[MessageObject]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"threads/{encode_path_param(thread_id)}/messages",
            method="POST",
            json={
                "role": role,
                "content": convert_and_respect_annotation_metadata(
                    object_=content, annotation=CreateMessageRequestContent, direction="write"
                ),
                "attachments": convert_and_respect_annotation_metadata(
                    object_=attachments,
                    annotation=typing.Optional[typing.Sequence[CreateMessageRequestAttachmentsItem]],
                    direction="write",
                ),
                "metadata": metadata,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MessageObject,
                    parse_obj_as(
                        type_=MessageObject,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_message(
        self, thread_id: str, message_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[MessageObject]:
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
        HttpResponse[MessageObject]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"threads/{encode_path_param(thread_id)}/messages/{encode_path_param(message_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MessageObject,
                    parse_obj_as(
                        type_=MessageObject,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def modify_message(
        self,
        thread_id: str,
        message_id: str,
        *,
        metadata: typing.Optional[Metadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[MessageObject]:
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
        HttpResponse[MessageObject]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"threads/{encode_path_param(thread_id)}/messages/{encode_path_param(message_id)}",
            method="POST",
            json={
                "metadata": metadata,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MessageObject,
                    parse_obj_as(
                        type_=MessageObject,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_message(
        self, thread_id: str, message_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DeleteMessageResponse]:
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
        HttpResponse[DeleteMessageResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"threads/{encode_path_param(thread_id)}/messages/{encode_path_param(message_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteMessageResponse,
                    parse_obj_as(
                        type_=DeleteMessageResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def list_runs(
        self,
        thread_id: str,
        *,
        limit: typing.Optional[int] = None,
        order: typing.Optional[ListRunsRequestOrder] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ListRunsResponse]:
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
        HttpResponse[ListRunsResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"threads/{encode_path_param(thread_id)}/runs",
            method="GET",
            params={
                "limit": limit,
                "order": order,
                "after": after,
                "before": before,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListRunsResponse,
                    parse_obj_as(
                        type_=ListRunsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[RunObject]:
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
        HttpResponse[RunObject]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"threads/{encode_path_param(thread_id)}/runs",
            method="POST",
            params={
                "include[]": include,
            },
            json={
                "assistant_id": assistant_id,
                "model": convert_and_respect_annotation_metadata(
                    object_=model, annotation=typing.Optional[CreateRunRequestModel], direction="write"
                ),
                "reasoning_effort": reasoning_effort,
                "instructions": instructions,
                "additional_instructions": additional_instructions,
                "additional_messages": convert_and_respect_annotation_metadata(
                    object_=additional_messages,
                    annotation=typing.Optional[typing.Sequence[CreateMessageRequest]],
                    direction="write",
                ),
                "tools": convert_and_respect_annotation_metadata(
                    object_=tools,
                    annotation=typing.Optional[typing.Sequence[CreateRunRequestToolsItem]],
                    direction="write",
                ),
                "metadata": metadata,
                "temperature": temperature,
                "top_p": top_p,
                "stream": stream,
                "max_prompt_tokens": max_prompt_tokens,
                "max_completion_tokens": max_completion_tokens,
                "truncation_strategy": convert_and_respect_annotation_metadata(
                    object_=truncation_strategy,
                    annotation=typing.Optional[CreateRunRequestTruncationStrategy],
                    direction="write",
                ),
                "tool_choice": convert_and_respect_annotation_metadata(
                    object_=tool_choice, annotation=typing.Optional[CreateRunRequestToolChoice], direction="write"
                ),
                "parallel_tool_calls": parallel_tool_calls,
                "response_format": convert_and_respect_annotation_metadata(
                    object_=response_format,
                    annotation=typing.Optional[CreateRunRequestResponseFormat],
                    direction="write",
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunObject,
                    parse_obj_as(
                        type_=RunObject,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_run(
        self, thread_id: str, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[RunObject]:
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
        HttpResponse[RunObject]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"threads/{encode_path_param(thread_id)}/runs/{encode_path_param(run_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunObject,
                    parse_obj_as(
                        type_=RunObject,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def modify_run(
        self,
        thread_id: str,
        run_id: str,
        *,
        metadata: typing.Optional[Metadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RunObject]:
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
        HttpResponse[RunObject]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"threads/{encode_path_param(thread_id)}/runs/{encode_path_param(run_id)}",
            method="POST",
            json={
                "metadata": metadata,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunObject,
                    parse_obj_as(
                        type_=RunObject,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def cancel_run(
        self, thread_id: str, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[RunObject]:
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
        HttpResponse[RunObject]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"threads/{encode_path_param(thread_id)}/runs/{encode_path_param(run_id)}/cancel",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunObject,
                    parse_obj_as(
                        type_=RunObject,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[ListRunStepsResponse]:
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
        HttpResponse[ListRunStepsResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"threads/{encode_path_param(thread_id)}/runs/{encode_path_param(run_id)}/steps",
            method="GET",
            params={
                "limit": limit,
                "order": order,
                "after": after,
                "before": before,
                "include[]": include,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListRunStepsResponse,
                    parse_obj_as(
                        type_=ListRunStepsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[RunStepObject]:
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
        HttpResponse[RunStepObject]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"threads/{encode_path_param(thread_id)}/runs/{encode_path_param(run_id)}/steps/{encode_path_param(step_id)}",
            method="GET",
            params={
                "include[]": include,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunStepObject,
                    parse_obj_as(
                        type_=RunStepObject,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def submit_tool_ouputs_to_run(
        self,
        thread_id: str,
        run_id: str,
        *,
        tool_outputs: typing.Sequence[SubmitToolOutputsRunRequestToolOutputsItem],
        stream: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RunObject]:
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
        HttpResponse[RunObject]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"threads/{encode_path_param(thread_id)}/runs/{encode_path_param(run_id)}/submit_tool_outputs",
            method="POST",
            json={
                "tool_outputs": convert_and_respect_annotation_metadata(
                    object_=tool_outputs,
                    annotation=typing.Sequence[SubmitToolOutputsRunRequestToolOutputsItem],
                    direction="write",
                ),
                "stream": stream,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunObject,
                    parse_obj_as(
                        type_=RunObject,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawAssistantsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_assistants(
        self,
        *,
        limit: typing.Optional[int] = None,
        order: typing.Optional[ListAssistantsRequestOrder] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ListAssistantsResponse]:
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
        AsyncHttpResponse[ListAssistantsResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "assistants",
            method="GET",
            params={
                "limit": limit,
                "order": order,
                "after": after,
                "before": before,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListAssistantsResponse,
                    parse_obj_as(
                        type_=ListAssistantsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[AssistantObject]:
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
        AsyncHttpResponse[AssistantObject]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "assistants",
            method="POST",
            json={
                "model": convert_and_respect_annotation_metadata(
                    object_=model, annotation=CreateAssistantRequestModel, direction="write"
                ),
                "name": name,
                "description": description,
                "instructions": instructions,
                "reasoning_effort": reasoning_effort,
                "tools": convert_and_respect_annotation_metadata(
                    object_=tools, annotation=typing.Sequence[CreateAssistantRequestToolsItem], direction="write"
                ),
                "tool_resources": convert_and_respect_annotation_metadata(
                    object_=tool_resources,
                    annotation=typing.Optional[CreateAssistantRequestToolResources],
                    direction="write",
                ),
                "metadata": metadata,
                "temperature": temperature,
                "top_p": top_p,
                "response_format": convert_and_respect_annotation_metadata(
                    object_=response_format,
                    annotation=typing.Optional[CreateAssistantRequestResponseFormat],
                    direction="write",
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AssistantObject,
                    parse_obj_as(
                        type_=AssistantObject,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_assistant(
        self, assistant_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AssistantObject]:
        """
        Parameters
        ----------
        assistant_id : str
            The ID of the assistant to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AssistantObject]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"assistants/{encode_path_param(assistant_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AssistantObject,
                    parse_obj_as(
                        type_=AssistantObject,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[AssistantObject]:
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
        AsyncHttpResponse[AssistantObject]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"assistants/{encode_path_param(assistant_id)}",
            method="POST",
            json={
                "model": convert_and_respect_annotation_metadata(
                    object_=model, annotation=ModifyAssistantRequestModel, direction="write"
                ),
                "reasoning_effort": reasoning_effort,
                "name": name,
                "description": description,
                "instructions": instructions,
                "tools": convert_and_respect_annotation_metadata(
                    object_=tools, annotation=typing.Sequence[ModifyAssistantRequestToolsItem], direction="write"
                ),
                "tool_resources": convert_and_respect_annotation_metadata(
                    object_=tool_resources,
                    annotation=typing.Optional[ModifyAssistantRequestToolResources],
                    direction="write",
                ),
                "metadata": metadata,
                "temperature": temperature,
                "top_p": top_p,
                "response_format": convert_and_respect_annotation_metadata(
                    object_=response_format,
                    annotation=typing.Optional[ModifyAssistantRequestResponseFormat],
                    direction="write",
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AssistantObject,
                    parse_obj_as(
                        type_=AssistantObject,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_assistant(
        self, assistant_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DeleteAssistantResponse]:
        """
        Parameters
        ----------
        assistant_id : str
            The ID of the assistant to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DeleteAssistantResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"assistants/{encode_path_param(assistant_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteAssistantResponse,
                    parse_obj_as(
                        type_=DeleteAssistantResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def create_thread(
        self,
        *,
        messages: typing.Optional[typing.Sequence[CreateMessageRequest]] = OMIT,
        tool_resources: typing.Optional[CreateThreadRequestToolResources] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ThreadObject]:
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
        AsyncHttpResponse[ThreadObject]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "threads",
            method="POST",
            json={
                "messages": convert_and_respect_annotation_metadata(
                    object_=messages, annotation=typing.Sequence[CreateMessageRequest], direction="write"
                ),
                "tool_resources": convert_and_respect_annotation_metadata(
                    object_=tool_resources,
                    annotation=typing.Optional[CreateThreadRequestToolResources],
                    direction="write",
                ),
                "metadata": metadata,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ThreadObject,
                    parse_obj_as(
                        type_=ThreadObject,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[RunObject]:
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
        AsyncHttpResponse[RunObject]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "threads/runs",
            method="POST",
            json={
                "assistant_id": assistant_id,
                "thread": convert_and_respect_annotation_metadata(
                    object_=thread, annotation=CreateThreadRequest, direction="write"
                ),
                "model": convert_and_respect_annotation_metadata(
                    object_=model, annotation=typing.Optional[CreateThreadAndRunRequestModel], direction="write"
                ),
                "instructions": instructions,
                "tools": convert_and_respect_annotation_metadata(
                    object_=tools,
                    annotation=typing.Optional[typing.Sequence[CreateThreadAndRunRequestToolsItem]],
                    direction="write",
                ),
                "tool_resources": convert_and_respect_annotation_metadata(
                    object_=tool_resources,
                    annotation=typing.Optional[CreateThreadAndRunRequestToolResources],
                    direction="write",
                ),
                "metadata": metadata,
                "temperature": temperature,
                "top_p": top_p,
                "stream": stream,
                "max_prompt_tokens": max_prompt_tokens,
                "max_completion_tokens": max_completion_tokens,
                "truncation_strategy": convert_and_respect_annotation_metadata(
                    object_=truncation_strategy,
                    annotation=typing.Optional[CreateThreadAndRunRequestTruncationStrategy],
                    direction="write",
                ),
                "tool_choice": convert_and_respect_annotation_metadata(
                    object_=tool_choice,
                    annotation=typing.Optional[CreateThreadAndRunRequestToolChoice],
                    direction="write",
                ),
                "parallel_tool_calls": parallel_tool_calls,
                "response_format": convert_and_respect_annotation_metadata(
                    object_=response_format,
                    annotation=typing.Optional[CreateThreadAndRunRequestResponseFormat],
                    direction="write",
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunObject,
                    parse_obj_as(
                        type_=RunObject,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_thread(
        self, thread_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ThreadObject]:
        """
        Parameters
        ----------
        thread_id : str
            The ID of the thread to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ThreadObject]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"threads/{encode_path_param(thread_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ThreadObject,
                    parse_obj_as(
                        type_=ThreadObject,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def modify_thread(
        self,
        thread_id: str,
        *,
        tool_resources: typing.Optional[ModifyThreadRequestToolResources] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ThreadObject]:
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
        AsyncHttpResponse[ThreadObject]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"threads/{encode_path_param(thread_id)}",
            method="POST",
            json={
                "tool_resources": convert_and_respect_annotation_metadata(
                    object_=tool_resources,
                    annotation=typing.Optional[ModifyThreadRequestToolResources],
                    direction="write",
                ),
                "metadata": metadata,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ThreadObject,
                    parse_obj_as(
                        type_=ThreadObject,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_thread(
        self, thread_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DeleteThreadResponse]:
        """
        Parameters
        ----------
        thread_id : str
            The ID of the thread to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DeleteThreadResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"threads/{encode_path_param(thread_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteThreadResponse,
                    parse_obj_as(
                        type_=DeleteThreadResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[ListMessagesResponse]:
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
        AsyncHttpResponse[ListMessagesResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"threads/{encode_path_param(thread_id)}/messages",
            method="GET",
            params={
                "limit": limit,
                "order": order,
                "after": after,
                "before": before,
                "run_id": run_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListMessagesResponse,
                    parse_obj_as(
                        type_=ListMessagesResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def create_message(
        self,
        thread_id: str,
        *,
        role: CreateMessageRequestRole,
        content: CreateMessageRequestContent,
        attachments: typing.Optional[typing.Sequence[CreateMessageRequestAttachmentsItem]] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[MessageObject]:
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
        AsyncHttpResponse[MessageObject]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"threads/{encode_path_param(thread_id)}/messages",
            method="POST",
            json={
                "role": role,
                "content": convert_and_respect_annotation_metadata(
                    object_=content, annotation=CreateMessageRequestContent, direction="write"
                ),
                "attachments": convert_and_respect_annotation_metadata(
                    object_=attachments,
                    annotation=typing.Optional[typing.Sequence[CreateMessageRequestAttachmentsItem]],
                    direction="write",
                ),
                "metadata": metadata,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MessageObject,
                    parse_obj_as(
                        type_=MessageObject,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_message(
        self, thread_id: str, message_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[MessageObject]:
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
        AsyncHttpResponse[MessageObject]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"threads/{encode_path_param(thread_id)}/messages/{encode_path_param(message_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MessageObject,
                    parse_obj_as(
                        type_=MessageObject,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def modify_message(
        self,
        thread_id: str,
        message_id: str,
        *,
        metadata: typing.Optional[Metadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[MessageObject]:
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
        AsyncHttpResponse[MessageObject]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"threads/{encode_path_param(thread_id)}/messages/{encode_path_param(message_id)}",
            method="POST",
            json={
                "metadata": metadata,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MessageObject,
                    parse_obj_as(
                        type_=MessageObject,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_message(
        self, thread_id: str, message_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DeleteMessageResponse]:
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
        AsyncHttpResponse[DeleteMessageResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"threads/{encode_path_param(thread_id)}/messages/{encode_path_param(message_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteMessageResponse,
                    parse_obj_as(
                        type_=DeleteMessageResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def list_runs(
        self,
        thread_id: str,
        *,
        limit: typing.Optional[int] = None,
        order: typing.Optional[ListRunsRequestOrder] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ListRunsResponse]:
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
        AsyncHttpResponse[ListRunsResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"threads/{encode_path_param(thread_id)}/runs",
            method="GET",
            params={
                "limit": limit,
                "order": order,
                "after": after,
                "before": before,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListRunsResponse,
                    parse_obj_as(
                        type_=ListRunsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[RunObject]:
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
        AsyncHttpResponse[RunObject]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"threads/{encode_path_param(thread_id)}/runs",
            method="POST",
            params={
                "include[]": include,
            },
            json={
                "assistant_id": assistant_id,
                "model": convert_and_respect_annotation_metadata(
                    object_=model, annotation=typing.Optional[CreateRunRequestModel], direction="write"
                ),
                "reasoning_effort": reasoning_effort,
                "instructions": instructions,
                "additional_instructions": additional_instructions,
                "additional_messages": convert_and_respect_annotation_metadata(
                    object_=additional_messages,
                    annotation=typing.Optional[typing.Sequence[CreateMessageRequest]],
                    direction="write",
                ),
                "tools": convert_and_respect_annotation_metadata(
                    object_=tools,
                    annotation=typing.Optional[typing.Sequence[CreateRunRequestToolsItem]],
                    direction="write",
                ),
                "metadata": metadata,
                "temperature": temperature,
                "top_p": top_p,
                "stream": stream,
                "max_prompt_tokens": max_prompt_tokens,
                "max_completion_tokens": max_completion_tokens,
                "truncation_strategy": convert_and_respect_annotation_metadata(
                    object_=truncation_strategy,
                    annotation=typing.Optional[CreateRunRequestTruncationStrategy],
                    direction="write",
                ),
                "tool_choice": convert_and_respect_annotation_metadata(
                    object_=tool_choice, annotation=typing.Optional[CreateRunRequestToolChoice], direction="write"
                ),
                "parallel_tool_calls": parallel_tool_calls,
                "response_format": convert_and_respect_annotation_metadata(
                    object_=response_format,
                    annotation=typing.Optional[CreateRunRequestResponseFormat],
                    direction="write",
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunObject,
                    parse_obj_as(
                        type_=RunObject,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_run(
        self, thread_id: str, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[RunObject]:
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
        AsyncHttpResponse[RunObject]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"threads/{encode_path_param(thread_id)}/runs/{encode_path_param(run_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunObject,
                    parse_obj_as(
                        type_=RunObject,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def modify_run(
        self,
        thread_id: str,
        run_id: str,
        *,
        metadata: typing.Optional[Metadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RunObject]:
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
        AsyncHttpResponse[RunObject]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"threads/{encode_path_param(thread_id)}/runs/{encode_path_param(run_id)}",
            method="POST",
            json={
                "metadata": metadata,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunObject,
                    parse_obj_as(
                        type_=RunObject,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def cancel_run(
        self, thread_id: str, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[RunObject]:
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
        AsyncHttpResponse[RunObject]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"threads/{encode_path_param(thread_id)}/runs/{encode_path_param(run_id)}/cancel",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunObject,
                    parse_obj_as(
                        type_=RunObject,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[ListRunStepsResponse]:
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
        AsyncHttpResponse[ListRunStepsResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"threads/{encode_path_param(thread_id)}/runs/{encode_path_param(run_id)}/steps",
            method="GET",
            params={
                "limit": limit,
                "order": order,
                "after": after,
                "before": before,
                "include[]": include,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListRunStepsResponse,
                    parse_obj_as(
                        type_=ListRunStepsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[RunStepObject]:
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
        AsyncHttpResponse[RunStepObject]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"threads/{encode_path_param(thread_id)}/runs/{encode_path_param(run_id)}/steps/{encode_path_param(step_id)}",
            method="GET",
            params={
                "include[]": include,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunStepObject,
                    parse_obj_as(
                        type_=RunStepObject,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def submit_tool_ouputs_to_run(
        self,
        thread_id: str,
        run_id: str,
        *,
        tool_outputs: typing.Sequence[SubmitToolOutputsRunRequestToolOutputsItem],
        stream: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RunObject]:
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
        AsyncHttpResponse[RunObject]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"threads/{encode_path_param(thread_id)}/runs/{encode_path_param(run_id)}/submit_tool_outputs",
            method="POST",
            json={
                "tool_outputs": convert_and_respect_annotation_metadata(
                    object_=tool_outputs,
                    annotation=typing.Sequence[SubmitToolOutputsRunRequestToolOutputsItem],
                    direction="write",
                ),
                "stream": stream,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunObject,
                    parse_obj_as(
                        type_=RunObject,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
