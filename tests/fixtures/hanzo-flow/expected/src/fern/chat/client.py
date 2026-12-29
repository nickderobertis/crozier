

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.cancel_flow_response import CancelFlowResponse
from ..types.event_delivery_type import EventDeliveryType
from ..types.flow_data_request import FlowDataRequest
from ..types.input_value_request import InputValueRequest
from ..types.vertex_build_response import VertexBuildResponse
from ..types.vertices_order_response import VerticesOrderResponse
from .raw_client import AsyncRawChatClient, RawChatClient


OMIT = typing.cast(typing.Any, ...)


class ChatClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawChatClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawChatClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawChatClient
        """
        return self._raw_client

    def retrieve_vertices_order(
        self,
        flow_id: str,
        *,
        stop_component_id: typing.Optional[str] = None,
        start_component_id: typing.Optional[str] = None,
        request: typing.Optional[FlowDataRequest] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VerticesOrderResponse:
        """
        Retrieve the vertices order for a given flow.

        Args:
            flow_id (str): The ID of the flow.
            background_tasks (BackgroundTasks): The background tasks.
            data (Optional[FlowDataRequest], optional): The flow data. Defaults to None.
            stop_component_id (str, optional): The ID of the stop component. Defaults to None.
            start_component_id (str, optional): The ID of the start component. Defaults to None.
            session (AsyncSession, optional): The session dependency.

        Returns:
            VerticesOrderResponse: The response containing the ordered vertex IDs and the run ID.

        Raises:
            HTTPException: If there is an error checking the build status.

        Parameters
        ----------
        flow_id : str

        stop_component_id : typing.Optional[str]

        start_component_id : typing.Optional[str]

        request : typing.Optional[FlowDataRequest]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VerticesOrderResponse
            Successful Response

        Examples
        --------
        from fern import FernApi, FlowDataRequest

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.chat.retrieve_vertices_order(
            flow_id="flow_id",
            request=FlowDataRequest(
                nodes=[{"key": "value"}],
                edges=[{"key": "value"}],
            ),
        )
        """
        _response = self._raw_client.retrieve_vertices_order(
            flow_id,
            stop_component_id=stop_component_id,
            start_component_id=start_component_id,
            request=request,
            request_options=request_options,
        )
        return _response.data

    def build_flow(
        self,
        flow_id: str,
        *,
        stop_component_id: typing.Optional[str] = None,
        start_component_id: typing.Optional[str] = None,
        log_builds: typing.Optional[bool] = None,
        flow_name: typing.Optional[str] = None,
        event_delivery: typing.Optional[EventDeliveryType] = None,
        inputs: typing.Optional[InputValueRequest] = OMIT,
        data: typing.Optional[FlowDataRequest] = OMIT,
        files: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Build and process a flow, returning a job ID for event polling.

        This endpoint requires authentication through the CurrentActiveUser dependency.
        For public flows that don't require authentication, use the /build_public_tmp/flow_id/flow endpoint.

        Args:
            flow_id: UUID of the flow to build
            background_tasks: Background tasks manager
            inputs: Optional input values for the flow
            data: Optional flow data
            files: Optional files to include
            stop_component_id: Optional ID of component to stop at
            start_component_id: Optional ID of component to start from
            log_builds: Whether to log the build process
            current_user: The authenticated user
            queue_service: Queue service for job management
            flow_name: Optional name for the flow
            event_delivery: Optional event delivery type - default is streaming

        Returns:
            Dict with job_id that can be used to poll for build status

        Parameters
        ----------
        flow_id : str

        stop_component_id : typing.Optional[str]

        start_component_id : typing.Optional[str]

        log_builds : typing.Optional[bool]

        flow_name : typing.Optional[str]

        event_delivery : typing.Optional[EventDeliveryType]

        inputs : typing.Optional[InputValueRequest]

        data : typing.Optional[FlowDataRequest]

        files : typing.Optional[typing.Sequence[str]]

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
        client.chat.build_flow(
            flow_id="flow_id",
        )
        """
        _response = self._raw_client.build_flow(
            flow_id,
            stop_component_id=stop_component_id,
            start_component_id=start_component_id,
            log_builds=log_builds,
            flow_name=flow_name,
            event_delivery=event_delivery,
            inputs=inputs,
            data=data,
            files=files,
            request_options=request_options,
        )
        return _response.data

    def get_build_events(
        self,
        job_id: str,
        *,
        event_delivery: typing.Optional[EventDeliveryType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Get events for a specific build job.

        Parameters
        ----------
        job_id : str

        event_delivery : typing.Optional[EventDeliveryType]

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
        client.chat.get_build_events(
            job_id="job_id",
        )
        """
        _response = self._raw_client.get_build_events(
            job_id, event_delivery=event_delivery, request_options=request_options
        )
        return _response.data

    def cancel_build(
        self, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CancelFlowResponse:
        """
        Cancel a specific build job.

        Parameters
        ----------
        job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CancelFlowResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.chat.cancel_build(
            job_id="job_id",
        )
        """
        _response = self._raw_client.cancel_build(job_id, request_options=request_options)
        return _response.data

    def build_vertex(
        self,
        flow_id: str,
        vertex_id: str,
        *,
        inputs: typing.Optional[InputValueRequest] = OMIT,
        files: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VertexBuildResponse:
        """
        Build a vertex instead of the entire graph.

        Args:
            flow_id (str): The ID of the flow.
            vertex_id (str): The ID of the vertex to build.
            background_tasks (BackgroundTasks): The background tasks dependency.
            inputs (Optional[InputValueRequest], optional): The input values for the vertex. Defaults to None.
            files (List[str], optional): The files to use. Defaults to None.
            current_user (Any, optional): The current user dependency. Defaults to Depends(get_current_active_user).

        Returns:
            VertexBuildResponse: The response containing the built vertex information.

        Raises:
            HTTPException: If there is an error building the vertex.

        Parameters
        ----------
        flow_id : str

        vertex_id : str

        inputs : typing.Optional[InputValueRequest]

        files : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VertexBuildResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.chat.build_vertex(
            flow_id="flow_id",
            vertex_id="vertex_id",
        )
        """
        _response = self._raw_client.build_vertex(
            flow_id, vertex_id, inputs=inputs, files=files, request_options=request_options
        )
        return _response.data

    def build_vertex_stream(
        self, flow_id: str, vertex_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Build a vertex instead of the entire graph.

        This function is responsible for building a single vertex instead of the entire graph.
        It takes the `flow_id` and `vertex_id` as required parameters, and an optional `session_id`.
        It also depends on the `ChatService` and `SessionService` services.

        If `session_id` is not provided, it retrieves the graph from the cache using the `chat_service`.
        If `session_id` is provided, it loads the session data using the `session_service`.

        Once the graph is obtained, it retrieves the specified vertex using the `vertex_id`.
        If the vertex does not support streaming, an error is raised.
        If the vertex has a built result, it sends the result as a chunk.
        If the vertex is not frozen or not built, it streams the vertex data.
        If the vertex has a result, it sends the result as a chunk.
        If none of the above conditions are met, an error is raised.

        If any exception occurs during the process, an error message is sent.
        Finally, the stream is closed.

        Returns:
            A `StreamingResponse` object with the streamed vertex data in text/event-stream format.

        Raises:
            HTTPException: If an error occurs while building the vertex.

        Parameters
        ----------
        flow_id : str

        vertex_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.chat.build_vertex_stream(
            flow_id="flow_id",
            vertex_id="vertex_id",
        )
        """
        _response = self._raw_client.build_vertex_stream(flow_id, vertex_id, request_options=request_options)
        return _response.data

    def build_public_tmp(
        self,
        flow_id: str,
        *,
        stop_component_id: typing.Optional[str] = None,
        start_component_id: typing.Optional[str] = None,
        log_builds: typing.Optional[bool] = None,
        flow_name: typing.Optional[str] = None,
        event_delivery: typing.Optional[EventDeliveryType] = None,
        inputs: typing.Optional[InputValueRequest] = OMIT,
        data: typing.Optional[FlowDataRequest] = OMIT,
        files: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Build a public flow without requiring authentication.

        This endpoint is specifically for public flows that don't require authentication.
        It uses a client_id cookie to create a deterministic flow ID for tracking purposes.

        The endpoint:
        1. Verifies the requested flow is marked as public in the database
        2. Creates a deterministic UUID based on client_id and flow_id
        3. Uses the flow owner's permissions to build the flow

        Requirements:
        - The flow must be marked as PUBLIC in the database
        - The request must include a client_id cookie

        Args:
            flow_id: UUID of the public flow to build
            background_tasks: Background tasks manager
            inputs: Optional input values for the flow
            data: Optional flow data
            files: Optional files to include
            stop_component_id: Optional ID of component to stop at
            start_component_id: Optional ID of component to start from
            log_builds: Whether to log the build process
            flow_name: Optional name for the flow
            request: FastAPI request object (needed for cookie access)
            queue_service: Queue service for job management
            event_delivery: Optional event delivery type - default is streaming

        Returns:
            Dict with job_id that can be used to poll for build status

        Parameters
        ----------
        flow_id : str

        stop_component_id : typing.Optional[str]

        start_component_id : typing.Optional[str]

        log_builds : typing.Optional[bool]

        flow_name : typing.Optional[str]

        event_delivery : typing.Optional[EventDeliveryType]

        inputs : typing.Optional[InputValueRequest]

        data : typing.Optional[FlowDataRequest]

        files : typing.Optional[typing.Sequence[str]]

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
        client.chat.build_public_tmp(
            flow_id="flow_id",
        )
        """
        _response = self._raw_client.build_public_tmp(
            flow_id,
            stop_component_id=stop_component_id,
            start_component_id=start_component_id,
            log_builds=log_builds,
            flow_name=flow_name,
            event_delivery=event_delivery,
            inputs=inputs,
            data=data,
            files=files,
            request_options=request_options,
        )
        return _response.data


class AsyncChatClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawChatClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawChatClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawChatClient
        """
        return self._raw_client

    async def retrieve_vertices_order(
        self,
        flow_id: str,
        *,
        stop_component_id: typing.Optional[str] = None,
        start_component_id: typing.Optional[str] = None,
        request: typing.Optional[FlowDataRequest] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VerticesOrderResponse:
        """
        Retrieve the vertices order for a given flow.

        Args:
            flow_id (str): The ID of the flow.
            background_tasks (BackgroundTasks): The background tasks.
            data (Optional[FlowDataRequest], optional): The flow data. Defaults to None.
            stop_component_id (str, optional): The ID of the stop component. Defaults to None.
            start_component_id (str, optional): The ID of the start component. Defaults to None.
            session (AsyncSession, optional): The session dependency.

        Returns:
            VerticesOrderResponse: The response containing the ordered vertex IDs and the run ID.

        Raises:
            HTTPException: If there is an error checking the build status.

        Parameters
        ----------
        flow_id : str

        stop_component_id : typing.Optional[str]

        start_component_id : typing.Optional[str]

        request : typing.Optional[FlowDataRequest]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VerticesOrderResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, FlowDataRequest

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.chat.retrieve_vertices_order(
                flow_id="flow_id",
                request=FlowDataRequest(
                    nodes=[{"key": "value"}],
                    edges=[{"key": "value"}],
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_vertices_order(
            flow_id,
            stop_component_id=stop_component_id,
            start_component_id=start_component_id,
            request=request,
            request_options=request_options,
        )
        return _response.data

    async def build_flow(
        self,
        flow_id: str,
        *,
        stop_component_id: typing.Optional[str] = None,
        start_component_id: typing.Optional[str] = None,
        log_builds: typing.Optional[bool] = None,
        flow_name: typing.Optional[str] = None,
        event_delivery: typing.Optional[EventDeliveryType] = None,
        inputs: typing.Optional[InputValueRequest] = OMIT,
        data: typing.Optional[FlowDataRequest] = OMIT,
        files: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Build and process a flow, returning a job ID for event polling.

        This endpoint requires authentication through the CurrentActiveUser dependency.
        For public flows that don't require authentication, use the /build_public_tmp/flow_id/flow endpoint.

        Args:
            flow_id: UUID of the flow to build
            background_tasks: Background tasks manager
            inputs: Optional input values for the flow
            data: Optional flow data
            files: Optional files to include
            stop_component_id: Optional ID of component to stop at
            start_component_id: Optional ID of component to start from
            log_builds: Whether to log the build process
            current_user: The authenticated user
            queue_service: Queue service for job management
            flow_name: Optional name for the flow
            event_delivery: Optional event delivery type - default is streaming

        Returns:
            Dict with job_id that can be used to poll for build status

        Parameters
        ----------
        flow_id : str

        stop_component_id : typing.Optional[str]

        start_component_id : typing.Optional[str]

        log_builds : typing.Optional[bool]

        flow_name : typing.Optional[str]

        event_delivery : typing.Optional[EventDeliveryType]

        inputs : typing.Optional[InputValueRequest]

        data : typing.Optional[FlowDataRequest]

        files : typing.Optional[typing.Sequence[str]]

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
            await client.chat.build_flow(
                flow_id="flow_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.build_flow(
            flow_id,
            stop_component_id=stop_component_id,
            start_component_id=start_component_id,
            log_builds=log_builds,
            flow_name=flow_name,
            event_delivery=event_delivery,
            inputs=inputs,
            data=data,
            files=files,
            request_options=request_options,
        )
        return _response.data

    async def get_build_events(
        self,
        job_id: str,
        *,
        event_delivery: typing.Optional[EventDeliveryType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Get events for a specific build job.

        Parameters
        ----------
        job_id : str

        event_delivery : typing.Optional[EventDeliveryType]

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
            await client.chat.get_build_events(
                job_id="job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_build_events(
            job_id, event_delivery=event_delivery, request_options=request_options
        )
        return _response.data

    async def cancel_build(
        self, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CancelFlowResponse:
        """
        Cancel a specific build job.

        Parameters
        ----------
        job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CancelFlowResponse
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
            await client.chat.cancel_build(
                job_id="job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_build(job_id, request_options=request_options)
        return _response.data

    async def build_vertex(
        self,
        flow_id: str,
        vertex_id: str,
        *,
        inputs: typing.Optional[InputValueRequest] = OMIT,
        files: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VertexBuildResponse:
        """
        Build a vertex instead of the entire graph.

        Args:
            flow_id (str): The ID of the flow.
            vertex_id (str): The ID of the vertex to build.
            background_tasks (BackgroundTasks): The background tasks dependency.
            inputs (Optional[InputValueRequest], optional): The input values for the vertex. Defaults to None.
            files (List[str], optional): The files to use. Defaults to None.
            current_user (Any, optional): The current user dependency. Defaults to Depends(get_current_active_user).

        Returns:
            VertexBuildResponse: The response containing the built vertex information.

        Raises:
            HTTPException: If there is an error building the vertex.

        Parameters
        ----------
        flow_id : str

        vertex_id : str

        inputs : typing.Optional[InputValueRequest]

        files : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VertexBuildResponse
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
            await client.chat.build_vertex(
                flow_id="flow_id",
                vertex_id="vertex_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.build_vertex(
            flow_id, vertex_id, inputs=inputs, files=files, request_options=request_options
        )
        return _response.data

    async def build_vertex_stream(
        self, flow_id: str, vertex_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Build a vertex instead of the entire graph.

        This function is responsible for building a single vertex instead of the entire graph.
        It takes the `flow_id` and `vertex_id` as required parameters, and an optional `session_id`.
        It also depends on the `ChatService` and `SessionService` services.

        If `session_id` is not provided, it retrieves the graph from the cache using the `chat_service`.
        If `session_id` is provided, it loads the session data using the `session_service`.

        Once the graph is obtained, it retrieves the specified vertex using the `vertex_id`.
        If the vertex does not support streaming, an error is raised.
        If the vertex has a built result, it sends the result as a chunk.
        If the vertex is not frozen or not built, it streams the vertex data.
        If the vertex has a result, it sends the result as a chunk.
        If none of the above conditions are met, an error is raised.

        If any exception occurs during the process, an error message is sent.
        Finally, the stream is closed.

        Returns:
            A `StreamingResponse` object with the streamed vertex data in text/event-stream format.

        Raises:
            HTTPException: If an error occurs while building the vertex.

        Parameters
        ----------
        flow_id : str

        vertex_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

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
            await client.chat.build_vertex_stream(
                flow_id="flow_id",
                vertex_id="vertex_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.build_vertex_stream(flow_id, vertex_id, request_options=request_options)
        return _response.data

    async def build_public_tmp(
        self,
        flow_id: str,
        *,
        stop_component_id: typing.Optional[str] = None,
        start_component_id: typing.Optional[str] = None,
        log_builds: typing.Optional[bool] = None,
        flow_name: typing.Optional[str] = None,
        event_delivery: typing.Optional[EventDeliveryType] = None,
        inputs: typing.Optional[InputValueRequest] = OMIT,
        data: typing.Optional[FlowDataRequest] = OMIT,
        files: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Build a public flow without requiring authentication.

        This endpoint is specifically for public flows that don't require authentication.
        It uses a client_id cookie to create a deterministic flow ID for tracking purposes.

        The endpoint:
        1. Verifies the requested flow is marked as public in the database
        2. Creates a deterministic UUID based on client_id and flow_id
        3. Uses the flow owner's permissions to build the flow

        Requirements:
        - The flow must be marked as PUBLIC in the database
        - The request must include a client_id cookie

        Args:
            flow_id: UUID of the public flow to build
            background_tasks: Background tasks manager
            inputs: Optional input values for the flow
            data: Optional flow data
            files: Optional files to include
            stop_component_id: Optional ID of component to stop at
            start_component_id: Optional ID of component to start from
            log_builds: Whether to log the build process
            flow_name: Optional name for the flow
            request: FastAPI request object (needed for cookie access)
            queue_service: Queue service for job management
            event_delivery: Optional event delivery type - default is streaming

        Returns:
            Dict with job_id that can be used to poll for build status

        Parameters
        ----------
        flow_id : str

        stop_component_id : typing.Optional[str]

        start_component_id : typing.Optional[str]

        log_builds : typing.Optional[bool]

        flow_name : typing.Optional[str]

        event_delivery : typing.Optional[EventDeliveryType]

        inputs : typing.Optional[InputValueRequest]

        data : typing.Optional[FlowDataRequest]

        files : typing.Optional[typing.Sequence[str]]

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
            await client.chat.build_public_tmp(
                flow_id="flow_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.build_public_tmp(
            flow_id,
            stop_component_id=stop_component_id,
            start_component_id=start_component_id,
            log_builds=log_builds,
            flow_name=flow_name,
            event_delivery=event_delivery,
            inputs=inputs,
            data=data,
            files=files,
            request_options=request_options,
        )
        return _response.data
