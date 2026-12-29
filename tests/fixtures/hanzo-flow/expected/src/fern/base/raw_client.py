

import typing
from json.decoder import JSONDecodeError

from .. import core
from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.config_response import ConfigResponse
from ..types.custom_component_response import CustomComponentResponse
from ..types.flow_api_v1schemas_upload_file_response import FlowApiV1SchemasUploadFileResponse
from ..types.http_validation_error import HttpValidationError
from ..types.input_value_request import InputValueRequest
from ..types.run_response import RunResponse
from ..types.simplified_api_request import SimplifiedApiRequest
from ..types.task_status_response import TaskStatusResponse
from ..types.tweaks import Tweaks
from .types.update_custom_component_request_field_value import UpdateCustomComponentRequestFieldValue
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawBaseClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_all(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[typing.Any]:
        """
        Retrieve all component types with compression for better performance.

        Returns a compressed response containing all available component types.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/all",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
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

    def simplified_run_flow(
        self,
        flow_id_or_name: str,
        *,
        stream: typing.Optional[bool] = None,
        user_id: typing.Optional[str] = None,
        input_request: typing.Optional[SimplifiedApiRequest] = OMIT,
        context: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Any]:
        """
        Executes a specified flow by ID with support for streaming and telemetry.

        This endpoint executes a flow identified by ID or name, with options for streaming the response
        and tracking execution metrics. It handles both streaming and non-streaming execution modes.

        Args:
            background_tasks (BackgroundTasks): FastAPI background task manager
            flow (FlowRead | None): The flow to execute, loaded via dependency
            input_request (SimplifiedAPIRequest | None): Input parameters for the flow
            stream (bool): Whether to stream the response
            api_key_user (UserRead): Authenticated user from API key
            context (dict | None): Optional context to pass to the flow
            http_request (Request): The incoming HTTP request for extracting global variables

        Returns:
            Union[StreamingResponse, RunResponse]: Either a streaming response for real-time results
            or a RunResponse with the complete execution results

        Raises:
            HTTPException: For flow not found (404) or invalid input (400)
            APIException: For internal execution errors (500)

        Notes:
            - Supports both streaming and non-streaming execution modes
            - Tracks execution time and success/failure via telemetry
            - Handles graceful client disconnection in streaming mode
            - Provides detailed error handling with appropriate HTTP status codes
            - Extracts global variables from HTTP headers with prefix X-FLOW-GLOBAL-VAR-*
            - Merges extracted variables with the context parameter as "request_variables"
            - In streaming mode, uses EventManager to handle events:
                - "add_message": New messages during execution
                - "token": Individual tokens during streaming
                - "end": Final execution result

        Parameters
        ----------
        flow_id_or_name : str

        stream : typing.Optional[bool]

        user_id : typing.Optional[str]

        input_request : typing.Optional[SimplifiedApiRequest]

        context : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/run/{encode_path_param(flow_id_or_name)}",
            method="POST",
            params={
                "stream": stream,
                "user_id": user_id,
            },
            json={
                "input_request": convert_and_respect_annotation_metadata(
                    object_=input_request, annotation=typing.Optional[SimplifiedApiRequest], direction="write"
                ),
                "context": context,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def webhook_run_flow(
        self,
        flow_id_or_name: str,
        *,
        user_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Dict[str, typing.Any]]:
        """
        Run a flow using a webhook request.

        Args:
            flow_id_or_name (str): The flow ID or endpoint name.
            flow (Flow): The flow to be executed.
            request (Request): The incoming HTTP request.
            background_tasks (BackgroundTasks): The background tasks manager.

        Returns:
            dict: A dictionary containing the status of the task.

        Raises:
            HTTPException: If the flow is not found or if there is an error processing the request.

        Parameters
        ----------
        flow_id_or_name : str

        user_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, typing.Any]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/webhook/{encode_path_param(flow_id_or_name)}",
            method="POST",
            params={
                "user_id": user_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, typing.Any],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.Any],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def experimental_run_flow(
        self,
        flow_id: str,
        *,
        inputs: typing.Optional[typing.Sequence[InputValueRequest]] = OMIT,
        outputs: typing.Optional[typing.Sequence[str]] = OMIT,
        tweaks: typing.Optional[Tweaks] = OMIT,
        stream: typing.Optional[bool] = OMIT,
        session_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RunResponse]:
        """
        Executes a specified flow by ID with optional input values, output selection, tweaks, and streaming capability.

        This endpoint supports running flows with caching to enhance performance and efficiency.

        ### Parameters:
        - `flow_id` (str): The unique identifier of the flow to be executed.
        - `inputs` (List[InputValueRequest], optional): A list of inputs specifying the input values and components
          for the flow. Each input can target specific components and provide custom values.
        - `outputs` (List[str], optional): A list of output names to retrieve from the executed flow.
          If not provided, all outputs are returned.
        - `tweaks` (Optional[Tweaks], optional): A dictionary of tweaks to customize the flow execution.
          The tweaks can be used to modify the flow's parameters and components.
          Tweaks can be overridden by the input values.
        - `stream` (bool, optional): Specifies whether the results should be streamed. Defaults to False.
        - `session_id` (Union[None, str], optional): An optional session ID to utilize existing session data for the flow
          execution.
        - `api_key_user` (User): The user associated with the current API key. Automatically resolved from the API key.

        ### Returns:
        A `RunResponse` object containing the selected outputs (or all if not specified) of the executed flow
        and the session ID.
        The structure of the response accommodates multiple inputs, providing a nested list of outputs for each input.

        ### Raises:
        HTTPException: Indicates issues with finding the specified flow, invalid input formats, or internal errors during
        flow execution.

        ### Example usage:
        ```json
        POST /run/flow_id
        x-api-key: YOUR_API_KEY
        Payload:
        {
            "inputs": [
                {"components": ["component1"], "input_value": "value1"},
                {"components": ["component3"], "input_value": "value2"}
            ],
            "outputs": ["Component Name", "component_id"],
            "tweaks": {"parameter_name": "value", "Component Name": {"parameter_name": "value"}, "component_id": {"parameter_name": "value"}}
            "stream": false
        }
        ```

        This endpoint facilitates complex flow executions with customized inputs, outputs, and configurations,
        catering to diverse application requirements.

        Parameters
        ----------
        flow_id : str

        inputs : typing.Optional[typing.Sequence[InputValueRequest]]

        outputs : typing.Optional[typing.Sequence[str]]

        tweaks : typing.Optional[Tweaks]

        stream : typing.Optional[bool]

        session_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RunResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/run/advanced/{encode_path_param(flow_id)}",
            method="POST",
            json={
                "inputs": convert_and_respect_annotation_metadata(
                    object_=inputs, annotation=typing.Optional[typing.Sequence[InputValueRequest]], direction="write"
                ),
                "outputs": outputs,
                "tweaks": convert_and_respect_annotation_metadata(
                    object_=tweaks, annotation=typing.Optional[Tweaks], direction="write"
                ),
                "stream": stream,
                "session_id": session_id,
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
                    RunResponse,
                    parse_obj_as(
                        type_=RunResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def process(
        self, flow_id: typing.Any, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Any]:
        """
        Endpoint to process an input with a given flow_id.

        Parameters
        ----------
        flow_id : typing.Any

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/predict/{encode_path_param(flow_id)}",
            method="POST",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_task_status(
        self, task_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[TaskStatusResponse]:
        """
        Get the status of a task by ID (Deprecated).

        This endpoint is deprecated and will be removed in a future version.

        Parameters
        ----------
        task_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TaskStatusResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/task/{encode_path_param(task_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TaskStatusResponse,
                    parse_obj_as(
                        type_=TaskStatusResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def create_upload_file(
        self, flow_id: str, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[FlowApiV1SchemasUploadFileResponse]:
        """
        Upload a file for a specific flow (Deprecated).

        This endpoint is deprecated and will be removed in a future version.

        Parameters
        ----------
        flow_id : str

        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FlowApiV1SchemasUploadFileResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/upload/{encode_path_param(flow_id)}",
            method="POST",
            data={},
            files={
                "file": file,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FlowApiV1SchemasUploadFileResponse,
                    parse_obj_as(
                        type_=FlowApiV1SchemasUploadFileResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_version(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[typing.Any]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/version",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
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

    def custom_component(
        self,
        *,
        code: str,
        frontend_node: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CustomComponentResponse]:
        """
        Parameters
        ----------
        code : str

        frontend_node : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CustomComponentResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/custom_component",
            method="POST",
            json={
                "code": code,
                "frontend_node": frontend_node,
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
                    CustomComponentResponse,
                    parse_obj_as(
                        type_=CustomComponentResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def custom_component_update(
        self,
        *,
        code: str,
        field: str,
        template: typing.Dict[str, typing.Any],
        frontend_node: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        field_value: typing.Optional[UpdateCustomComponentRequestFieldValue] = OMIT,
        tool_mode: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Any]:
        """
        Update an existing custom component with new code and configuration.

        Processes the provided code and template updates, applies parameter changes (including those loaded from the
        database), updates the component's build configuration, and validates outputs. Returns the updated component node as
        a JSON-serializable dictionary.

        Raises:
            HTTPException: If an error occurs during component building or updating.
            SerializationError: If serialization of the updated component node fails.

        Parameters
        ----------
        code : str

        field : str

        template : typing.Dict[str, typing.Any]

        frontend_node : typing.Optional[typing.Dict[str, typing.Any]]

        field_value : typing.Optional[UpdateCustomComponentRequestFieldValue]

        tool_mode : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/custom_component/update",
            method="POST",
            json={
                "code": code,
                "frontend_node": frontend_node,
                "field": field,
                "field_value": convert_and_respect_annotation_metadata(
                    object_=field_value,
                    annotation=typing.Optional[UpdateCustomComponentRequestFieldValue],
                    direction="write",
                ),
                "template": template,
                "tool_mode": tool_mode,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[ConfigResponse]:
        """
        Retrieve the current application configuration settings.

        Returns:
            ConfigResponse: The configuration settings of the application.

        Raises:
            HTTPException: If an error occurs while retrieving the configuration.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ConfigResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/config",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ConfigResponse,
                    parse_obj_as(
                        type_=ConfigResponse,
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


class AsyncRawBaseClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_all(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
        """
        Retrieve all component types with compression for better performance.

        Returns a compressed response containing all available component types.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/all",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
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

    async def simplified_run_flow(
        self,
        flow_id_or_name: str,
        *,
        stream: typing.Optional[bool] = None,
        user_id: typing.Optional[str] = None,
        input_request: typing.Optional[SimplifiedApiRequest] = OMIT,
        context: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Any]:
        """
        Executes a specified flow by ID with support for streaming and telemetry.

        This endpoint executes a flow identified by ID or name, with options for streaming the response
        and tracking execution metrics. It handles both streaming and non-streaming execution modes.

        Args:
            background_tasks (BackgroundTasks): FastAPI background task manager
            flow (FlowRead | None): The flow to execute, loaded via dependency
            input_request (SimplifiedAPIRequest | None): Input parameters for the flow
            stream (bool): Whether to stream the response
            api_key_user (UserRead): Authenticated user from API key
            context (dict | None): Optional context to pass to the flow
            http_request (Request): The incoming HTTP request for extracting global variables

        Returns:
            Union[StreamingResponse, RunResponse]: Either a streaming response for real-time results
            or a RunResponse with the complete execution results

        Raises:
            HTTPException: For flow not found (404) or invalid input (400)
            APIException: For internal execution errors (500)

        Notes:
            - Supports both streaming and non-streaming execution modes
            - Tracks execution time and success/failure via telemetry
            - Handles graceful client disconnection in streaming mode
            - Provides detailed error handling with appropriate HTTP status codes
            - Extracts global variables from HTTP headers with prefix X-FLOW-GLOBAL-VAR-*
            - Merges extracted variables with the context parameter as "request_variables"
            - In streaming mode, uses EventManager to handle events:
                - "add_message": New messages during execution
                - "token": Individual tokens during streaming
                - "end": Final execution result

        Parameters
        ----------
        flow_id_or_name : str

        stream : typing.Optional[bool]

        user_id : typing.Optional[str]

        input_request : typing.Optional[SimplifiedApiRequest]

        context : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/run/{encode_path_param(flow_id_or_name)}",
            method="POST",
            params={
                "stream": stream,
                "user_id": user_id,
            },
            json={
                "input_request": convert_and_respect_annotation_metadata(
                    object_=input_request, annotation=typing.Optional[SimplifiedApiRequest], direction="write"
                ),
                "context": context,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def webhook_run_flow(
        self,
        flow_id_or_name: str,
        *,
        user_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Dict[str, typing.Any]]:
        """
        Run a flow using a webhook request.

        Args:
            flow_id_or_name (str): The flow ID or endpoint name.
            flow (Flow): The flow to be executed.
            request (Request): The incoming HTTP request.
            background_tasks (BackgroundTasks): The background tasks manager.

        Returns:
            dict: A dictionary containing the status of the task.

        Raises:
            HTTPException: If the flow is not found or if there is an error processing the request.

        Parameters
        ----------
        flow_id_or_name : str

        user_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, typing.Any]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/webhook/{encode_path_param(flow_id_or_name)}",
            method="POST",
            params={
                "user_id": user_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, typing.Any],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.Any],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def experimental_run_flow(
        self,
        flow_id: str,
        *,
        inputs: typing.Optional[typing.Sequence[InputValueRequest]] = OMIT,
        outputs: typing.Optional[typing.Sequence[str]] = OMIT,
        tweaks: typing.Optional[Tweaks] = OMIT,
        stream: typing.Optional[bool] = OMIT,
        session_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RunResponse]:
        """
        Executes a specified flow by ID with optional input values, output selection, tweaks, and streaming capability.

        This endpoint supports running flows with caching to enhance performance and efficiency.

        ### Parameters:
        - `flow_id` (str): The unique identifier of the flow to be executed.
        - `inputs` (List[InputValueRequest], optional): A list of inputs specifying the input values and components
          for the flow. Each input can target specific components and provide custom values.
        - `outputs` (List[str], optional): A list of output names to retrieve from the executed flow.
          If not provided, all outputs are returned.
        - `tweaks` (Optional[Tweaks], optional): A dictionary of tweaks to customize the flow execution.
          The tweaks can be used to modify the flow's parameters and components.
          Tweaks can be overridden by the input values.
        - `stream` (bool, optional): Specifies whether the results should be streamed. Defaults to False.
        - `session_id` (Union[None, str], optional): An optional session ID to utilize existing session data for the flow
          execution.
        - `api_key_user` (User): The user associated with the current API key. Automatically resolved from the API key.

        ### Returns:
        A `RunResponse` object containing the selected outputs (or all if not specified) of the executed flow
        and the session ID.
        The structure of the response accommodates multiple inputs, providing a nested list of outputs for each input.

        ### Raises:
        HTTPException: Indicates issues with finding the specified flow, invalid input formats, or internal errors during
        flow execution.

        ### Example usage:
        ```json
        POST /run/flow_id
        x-api-key: YOUR_API_KEY
        Payload:
        {
            "inputs": [
                {"components": ["component1"], "input_value": "value1"},
                {"components": ["component3"], "input_value": "value2"}
            ],
            "outputs": ["Component Name", "component_id"],
            "tweaks": {"parameter_name": "value", "Component Name": {"parameter_name": "value"}, "component_id": {"parameter_name": "value"}}
            "stream": false
        }
        ```

        This endpoint facilitates complex flow executions with customized inputs, outputs, and configurations,
        catering to diverse application requirements.

        Parameters
        ----------
        flow_id : str

        inputs : typing.Optional[typing.Sequence[InputValueRequest]]

        outputs : typing.Optional[typing.Sequence[str]]

        tweaks : typing.Optional[Tweaks]

        stream : typing.Optional[bool]

        session_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RunResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/run/advanced/{encode_path_param(flow_id)}",
            method="POST",
            json={
                "inputs": convert_and_respect_annotation_metadata(
                    object_=inputs, annotation=typing.Optional[typing.Sequence[InputValueRequest]], direction="write"
                ),
                "outputs": outputs,
                "tweaks": convert_and_respect_annotation_metadata(
                    object_=tweaks, annotation=typing.Optional[Tweaks], direction="write"
                ),
                "stream": stream,
                "session_id": session_id,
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
                    RunResponse,
                    parse_obj_as(
                        type_=RunResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def process(
        self, flow_id: typing.Any, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
        """
        Endpoint to process an input with a given flow_id.

        Parameters
        ----------
        flow_id : typing.Any

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/predict/{encode_path_param(flow_id)}",
            method="POST",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_task_status(
        self, task_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[TaskStatusResponse]:
        """
        Get the status of a task by ID (Deprecated).

        This endpoint is deprecated and will be removed in a future version.

        Parameters
        ----------
        task_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TaskStatusResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/task/{encode_path_param(task_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TaskStatusResponse,
                    parse_obj_as(
                        type_=TaskStatusResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def create_upload_file(
        self, flow_id: str, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[FlowApiV1SchemasUploadFileResponse]:
        """
        Upload a file for a specific flow (Deprecated).

        This endpoint is deprecated and will be removed in a future version.

        Parameters
        ----------
        flow_id : str

        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FlowApiV1SchemasUploadFileResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/upload/{encode_path_param(flow_id)}",
            method="POST",
            data={},
            files={
                "file": file,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FlowApiV1SchemasUploadFileResponse,
                    parse_obj_as(
                        type_=FlowApiV1SchemasUploadFileResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_version(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/version",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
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

    async def custom_component(
        self,
        *,
        code: str,
        frontend_node: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CustomComponentResponse]:
        """
        Parameters
        ----------
        code : str

        frontend_node : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CustomComponentResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/custom_component",
            method="POST",
            json={
                "code": code,
                "frontend_node": frontend_node,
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
                    CustomComponentResponse,
                    parse_obj_as(
                        type_=CustomComponentResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def custom_component_update(
        self,
        *,
        code: str,
        field: str,
        template: typing.Dict[str, typing.Any],
        frontend_node: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        field_value: typing.Optional[UpdateCustomComponentRequestFieldValue] = OMIT,
        tool_mode: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Any]:
        """
        Update an existing custom component with new code and configuration.

        Processes the provided code and template updates, applies parameter changes (including those loaded from the
        database), updates the component's build configuration, and validates outputs. Returns the updated component node as
        a JSON-serializable dictionary.

        Raises:
            HTTPException: If an error occurs during component building or updating.
            SerializationError: If serialization of the updated component node fails.

        Parameters
        ----------
        code : str

        field : str

        template : typing.Dict[str, typing.Any]

        frontend_node : typing.Optional[typing.Dict[str, typing.Any]]

        field_value : typing.Optional[UpdateCustomComponentRequestFieldValue]

        tool_mode : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/custom_component/update",
            method="POST",
            json={
                "code": code,
                "frontend_node": frontend_node,
                "field": field,
                "field_value": convert_and_respect_annotation_metadata(
                    object_=field_value,
                    annotation=typing.Optional[UpdateCustomComponentRequestFieldValue],
                    direction="write",
                ),
                "template": template,
                "tool_mode": tool_mode,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_config(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ConfigResponse]:
        """
        Retrieve the current application configuration settings.

        Returns:
            ConfigResponse: The configuration settings of the application.

        Raises:
            HTTPException: If an error occurs while retrieving the configuration.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ConfigResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/config",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ConfigResponse,
                    parse_obj_as(
                        type_=ConfigResponse,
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
