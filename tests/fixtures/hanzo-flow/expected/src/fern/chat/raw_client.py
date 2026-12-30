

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
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.cancel_flow_response import CancelFlowResponse
from ..types.event_delivery_type import EventDeliveryType
from ..types.flow_data_request import FlowDataRequest
from ..types.http_validation_error import HttpValidationError
from ..types.input_value_request import InputValueRequest
from ..types.vertex_build_response import VertexBuildResponse
from ..types.vertices_order_response import VerticesOrderResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawChatClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def retrieve_vertices_order(
        self,
        flow_id: str,
        *,
        stop_component_id: typing.Optional[str] = None,
        start_component_id: typing.Optional[str] = None,
        request: typing.Optional[FlowDataRequest] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[VerticesOrderResponse]:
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
        HttpResponse[VerticesOrderResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/build/{encode_path_param(flow_id)}/vertices",
            method="POST",
            params={
                "stop_component_id": stop_component_id,
                "start_component_id": start_component_id,
            },
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Optional[FlowDataRequest], direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VerticesOrderResponse,
                    parse_obj_as(
                        type_=VerticesOrderResponse,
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
    ) -> HttpResponse[typing.Any]:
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
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/build/{encode_path_param(flow_id)}/flow",
            method="POST",
            params={
                "stop_component_id": stop_component_id,
                "start_component_id": start_component_id,
                "log_builds": log_builds,
                "flow_name": flow_name,
                "event_delivery": event_delivery,
            },
            json={
                "inputs": convert_and_respect_annotation_metadata(
                    object_=inputs, annotation=typing.Optional[InputValueRequest], direction="write"
                ),
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Optional[FlowDataRequest], direction="write"
                ),
                "files": files,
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

    def get_build_events(
        self,
        job_id: str,
        *,
        event_delivery: typing.Optional[EventDeliveryType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Any]:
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
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/build/{encode_path_param(job_id)}/events",
            method="GET",
            params={
                "event_delivery": event_delivery,
            },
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

    def cancel_build(
        self, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CancelFlowResponse]:
        """
        Cancel a specific build job.

        Parameters
        ----------
        job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CancelFlowResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/build/{encode_path_param(job_id)}/cancel",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CancelFlowResponse,
                    parse_obj_as(
                        type_=CancelFlowResponse,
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

    def build_vertex(
        self,
        flow_id: str,
        vertex_id: str,
        *,
        inputs: typing.Optional[InputValueRequest] = OMIT,
        files: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[VertexBuildResponse]:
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
        HttpResponse[VertexBuildResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/build/{encode_path_param(flow_id)}/vertices/{encode_path_param(vertex_id)}",
            method="POST",
            json={
                "inputs": convert_and_respect_annotation_metadata(
                    object_=inputs, annotation=typing.Optional[InputValueRequest], direction="write"
                ),
                "files": files,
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
                    VertexBuildResponse,
                    parse_obj_as(
                        type_=VertexBuildResponse,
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

    def build_vertex_stream(
        self, flow_id: str, vertex_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/build/{encode_path_param(flow_id)}/{encode_path_param(vertex_id)}/stream",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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
    ) -> HttpResponse[typing.Any]:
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
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/build_public_tmp/{encode_path_param(flow_id)}/flow",
            method="POST",
            params={
                "stop_component_id": stop_component_id,
                "start_component_id": start_component_id,
                "log_builds": log_builds,
                "flow_name": flow_name,
                "event_delivery": event_delivery,
            },
            json={
                "inputs": convert_and_respect_annotation_metadata(
                    object_=inputs, annotation=typing.Optional[InputValueRequest], direction="write"
                ),
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Optional[FlowDataRequest], direction="write"
                ),
                "files": files,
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


class AsyncRawChatClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def retrieve_vertices_order(
        self,
        flow_id: str,
        *,
        stop_component_id: typing.Optional[str] = None,
        start_component_id: typing.Optional[str] = None,
        request: typing.Optional[FlowDataRequest] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[VerticesOrderResponse]:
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
        AsyncHttpResponse[VerticesOrderResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/build/{encode_path_param(flow_id)}/vertices",
            method="POST",
            params={
                "stop_component_id": stop_component_id,
                "start_component_id": start_component_id,
            },
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Optional[FlowDataRequest], direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    VerticesOrderResponse,
                    parse_obj_as(
                        type_=VerticesOrderResponse,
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
    ) -> AsyncHttpResponse[typing.Any]:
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
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/build/{encode_path_param(flow_id)}/flow",
            method="POST",
            params={
                "stop_component_id": stop_component_id,
                "start_component_id": start_component_id,
                "log_builds": log_builds,
                "flow_name": flow_name,
                "event_delivery": event_delivery,
            },
            json={
                "inputs": convert_and_respect_annotation_metadata(
                    object_=inputs, annotation=typing.Optional[InputValueRequest], direction="write"
                ),
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Optional[FlowDataRequest], direction="write"
                ),
                "files": files,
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

    async def get_build_events(
        self,
        job_id: str,
        *,
        event_delivery: typing.Optional[EventDeliveryType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Any]:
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
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/build/{encode_path_param(job_id)}/events",
            method="GET",
            params={
                "event_delivery": event_delivery,
            },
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

    async def cancel_build(
        self, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CancelFlowResponse]:
        """
        Cancel a specific build job.

        Parameters
        ----------
        job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CancelFlowResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/build/{encode_path_param(job_id)}/cancel",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CancelFlowResponse,
                    parse_obj_as(
                        type_=CancelFlowResponse,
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

    async def build_vertex(
        self,
        flow_id: str,
        vertex_id: str,
        *,
        inputs: typing.Optional[InputValueRequest] = OMIT,
        files: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[VertexBuildResponse]:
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
        AsyncHttpResponse[VertexBuildResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/build/{encode_path_param(flow_id)}/vertices/{encode_path_param(vertex_id)}",
            method="POST",
            json={
                "inputs": convert_and_respect_annotation_metadata(
                    object_=inputs, annotation=typing.Optional[InputValueRequest], direction="write"
                ),
                "files": files,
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
                    VertexBuildResponse,
                    parse_obj_as(
                        type_=VertexBuildResponse,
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

    async def build_vertex_stream(
        self, flow_id: str, vertex_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/build/{encode_path_param(flow_id)}/{encode_path_param(vertex_id)}/stream",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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
    ) -> AsyncHttpResponse[typing.Any]:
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
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/build_public_tmp/{encode_path_param(flow_id)}/flow",
            method="POST",
            params={
                "stop_component_id": stop_component_id,
                "start_component_id": start_component_id,
                "log_builds": log_builds,
                "flow_name": flow_name,
                "event_delivery": event_delivery,
            },
            json={
                "inputs": convert_and_respect_annotation_metadata(
                    object_=inputs, annotation=typing.Optional[InputValueRequest], direction="write"
                ),
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=typing.Optional[FlowDataRequest], direction="write"
                ),
                "files": files,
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
