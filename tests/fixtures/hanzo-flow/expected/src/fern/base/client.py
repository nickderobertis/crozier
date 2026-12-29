

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.config_response import ConfigResponse
from ..types.custom_component_response import CustomComponentResponse
from ..types.flow_api_v1schemas_upload_file_response import FlowApiV1SchemasUploadFileResponse
from ..types.input_value_request import InputValueRequest
from ..types.run_response import RunResponse
from ..types.simplified_api_request import SimplifiedApiRequest
from ..types.task_status_response import TaskStatusResponse
from ..types.tweaks import Tweaks
from .raw_client import AsyncRawBaseClient, RawBaseClient
from .types.update_custom_component_request_field_value import UpdateCustomComponentRequestFieldValue


OMIT = typing.cast(typing.Any, ...)


class BaseClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBaseClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBaseClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBaseClient
        """
        return self._raw_client

    def get_all(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Retrieve all component types with compression for better performance.

        Returns a compressed response containing all available component types.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.base.get_all()
        """
        _response = self._raw_client.get_all(request_options=request_options)
        return _response.data

    def simplified_run_flow(
        self,
        flow_id_or_name: str,
        *,
        stream: typing.Optional[bool] = None,
        user_id: typing.Optional[str] = None,
        input_request: typing.Optional[SimplifiedApiRequest] = OMIT,
        context: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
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
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.base.simplified_run_flow(
            flow_id_or_name="flow_id_or_name",
        )
        """
        _response = self._raw_client.simplified_run_flow(
            flow_id_or_name,
            stream=stream,
            user_id=user_id,
            input_request=input_request,
            context=context,
            request_options=request_options,
        )
        return _response.data

    def webhook_run_flow(
        self,
        flow_id_or_name: str,
        *,
        user_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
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
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.base.webhook_run_flow(
            flow_id_or_name="flow_id_or_name",
        )
        """
        _response = self._raw_client.webhook_run_flow(flow_id_or_name, user_id=user_id, request_options=request_options)
        return _response.data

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
    ) -> RunResponse:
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
        RunResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.base.experimental_run_flow(
            flow_id="flow_id",
        )
        """
        _response = self._raw_client.experimental_run_flow(
            flow_id,
            inputs=inputs,
            outputs=outputs,
            tweaks=tweaks,
            stream=stream,
            session_id=session_id,
            request_options=request_options,
        )
        return _response.data

    def process(self, flow_id: typing.Any, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Endpoint to process an input with a given flow_id.

        Parameters
        ----------
        flow_id : typing.Any

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.base.process(
            flow_id="_flow_id",
        )
        """
        _response = self._raw_client.process(flow_id, request_options=request_options)
        return _response.data

    def get_task_status(
        self, task_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TaskStatusResponse:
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
        TaskStatusResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.base.get_task_status(
            task_id="_task_id",
        )
        """
        _response = self._raw_client.get_task_status(task_id, request_options=request_options)
        return _response.data

    def create_upload_file(
        self, flow_id: str, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> FlowApiV1SchemasUploadFileResponse:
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
        FlowApiV1SchemasUploadFileResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.base.create_upload_file(
            flow_id="flow_id",
        )
        """
        _response = self._raw_client.create_upload_file(flow_id, file=file, request_options=request_options)
        return _response.data

    def get_version(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.base.get_version()
        """
        _response = self._raw_client.get_version(request_options=request_options)
        return _response.data

    def custom_component(
        self,
        *,
        code: str,
        frontend_node: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CustomComponentResponse:
        """
        Parameters
        ----------
        code : str

        frontend_node : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomComponentResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.base.custom_component(
            code="code",
        )
        """
        _response = self._raw_client.custom_component(
            code=code, frontend_node=frontend_node, request_options=request_options
        )
        return _response.data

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
    ) -> typing.Any:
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
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.base.custom_component_update(
            code="code",
            field="field",
            template={"key": "value"},
        )
        """
        _response = self._raw_client.custom_component_update(
            code=code,
            field=field,
            template=template,
            frontend_node=frontend_node,
            field_value=field_value,
            tool_mode=tool_mode,
            request_options=request_options,
        )
        return _response.data

    def get_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> ConfigResponse:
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
        ConfigResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.base.get_config()
        """
        _response = self._raw_client.get_config(request_options=request_options)
        return _response.data


class AsyncBaseClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBaseClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBaseClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBaseClient
        """
        return self._raw_client

    async def get_all(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Retrieve all component types with compression for better performance.

        Returns a compressed response containing all available component types.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.base.get_all()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all(request_options=request_options)
        return _response.data

    async def simplified_run_flow(
        self,
        flow_id_or_name: str,
        *,
        stream: typing.Optional[bool] = None,
        user_id: typing.Optional[str] = None,
        input_request: typing.Optional[SimplifiedApiRequest] = OMIT,
        context: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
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
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.base.simplified_run_flow(
                flow_id_or_name="flow_id_or_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.simplified_run_flow(
            flow_id_or_name,
            stream=stream,
            user_id=user_id,
            input_request=input_request,
            context=context,
            request_options=request_options,
        )
        return _response.data

    async def webhook_run_flow(
        self,
        flow_id_or_name: str,
        *,
        user_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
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
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.base.webhook_run_flow(
                flow_id_or_name="flow_id_or_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.webhook_run_flow(
            flow_id_or_name, user_id=user_id, request_options=request_options
        )
        return _response.data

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
    ) -> RunResponse:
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
        RunResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.base.experimental_run_flow(
                flow_id="flow_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.experimental_run_flow(
            flow_id,
            inputs=inputs,
            outputs=outputs,
            tweaks=tweaks,
            stream=stream,
            session_id=session_id,
            request_options=request_options,
        )
        return _response.data

    async def process(
        self, flow_id: typing.Any, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Endpoint to process an input with a given flow_id.

        Parameters
        ----------
        flow_id : typing.Any

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.base.process(
                flow_id="_flow_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.process(flow_id, request_options=request_options)
        return _response.data

    async def get_task_status(
        self, task_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TaskStatusResponse:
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
        TaskStatusResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.base.get_task_status(
                task_id="_task_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_task_status(task_id, request_options=request_options)
        return _response.data

    async def create_upload_file(
        self, flow_id: str, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> FlowApiV1SchemasUploadFileResponse:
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
        FlowApiV1SchemasUploadFileResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.base.create_upload_file(
                flow_id="flow_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_upload_file(flow_id, file=file, request_options=request_options)
        return _response.data

    async def get_version(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.base.get_version()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_version(request_options=request_options)
        return _response.data

    async def custom_component(
        self,
        *,
        code: str,
        frontend_node: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CustomComponentResponse:
        """
        Parameters
        ----------
        code : str

        frontend_node : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomComponentResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.base.custom_component(
                code="code",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.custom_component(
            code=code, frontend_node=frontend_node, request_options=request_options
        )
        return _response.data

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
    ) -> typing.Any:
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
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.base.custom_component_update(
                code="code",
                field="field",
                template={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.custom_component_update(
            code=code,
            field=field,
            template=template,
            frontend_node=frontend_node,
            field_value=field_value,
            tool_mode=tool_mode,
            request_options=request_options,
        )
        return _response.data

    async def get_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> ConfigResponse:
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
        ConfigResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.base.get_config()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_config(request_options=request_options)
        return _response.data
