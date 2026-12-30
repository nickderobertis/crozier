

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawOpenAiResponsesApiClient, RawOpenAiResponsesApiClient


OMIT = typing.cast(typing.Any, ...)


class OpenAiResponsesApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawOpenAiResponsesApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawOpenAiResponsesApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawOpenAiResponsesApiClient
        """
        return self._raw_client

    def create_response(
        self,
        *,
        model: str,
        input: str,
        stream: typing.Optional[bool] = OMIT,
        background: typing.Optional[bool] = OMIT,
        tools: typing.Optional[typing.Sequence[typing.Any]] = OMIT,
        previous_response_id: typing.Optional[str] = OMIT,
        include: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Create a response using OpenAI Responses API format.

        This endpoint accepts a flow_id in the model parameter and processes
        the input through the specified Flow flow.

        Args:
            request: OpenAI Responses API request with model (flow_id) and input
            background_tasks: FastAPI background task manager
            api_key_user: Authenticated user from API key
            http_request: The incoming HTTP request
            telemetry_service: Telemetry service for logging

        Returns:
            OpenAI-compatible response or streaming response

        Raises:
            HTTPException: For validation errors or flow execution issues

        Parameters
        ----------
        model : str
            The flow ID to execute (used instead of OpenAI model)

        input : str
            The input text to process

        stream : typing.Optional[bool]
            Whether to stream the response

        background : typing.Optional[bool]
            Whether to process in background

        tools : typing.Optional[typing.Sequence[typing.Any]]
            Tools are not supported yet

        previous_response_id : typing.Optional[str]
            ID of previous response to continue conversation

        include : typing.Optional[typing.Sequence[str]]
            Additional response data to include, e.g., ['tool_call.results']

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
        client.open_ai_responses_api.create_response(
            model="model",
            input="input",
        )
        """
        _response = self._raw_client.create_response(
            model=model,
            input=input,
            stream=stream,
            background=background,
            tools=tools,
            previous_response_id=previous_response_id,
            include=include,
            request_options=request_options,
        )
        return _response.data


class AsyncOpenAiResponsesApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawOpenAiResponsesApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawOpenAiResponsesApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawOpenAiResponsesApiClient
        """
        return self._raw_client

    async def create_response(
        self,
        *,
        model: str,
        input: str,
        stream: typing.Optional[bool] = OMIT,
        background: typing.Optional[bool] = OMIT,
        tools: typing.Optional[typing.Sequence[typing.Any]] = OMIT,
        previous_response_id: typing.Optional[str] = OMIT,
        include: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Create a response using OpenAI Responses API format.

        This endpoint accepts a flow_id in the model parameter and processes
        the input through the specified Flow flow.

        Args:
            request: OpenAI Responses API request with model (flow_id) and input
            background_tasks: FastAPI background task manager
            api_key_user: Authenticated user from API key
            http_request: The incoming HTTP request
            telemetry_service: Telemetry service for logging

        Returns:
            OpenAI-compatible response or streaming response

        Raises:
            HTTPException: For validation errors or flow execution issues

        Parameters
        ----------
        model : str
            The flow ID to execute (used instead of OpenAI model)

        input : str
            The input text to process

        stream : typing.Optional[bool]
            Whether to stream the response

        background : typing.Optional[bool]
            Whether to process in background

        tools : typing.Optional[typing.Sequence[typing.Any]]
            Tools are not supported yet

        previous_response_id : typing.Optional[str]
            ID of previous response to continue conversation

        include : typing.Optional[typing.Sequence[str]]
            Additional response data to include, e.g., ['tool_call.results']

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
            await client.open_ai_responses_api.create_response(
                model="model",
                input="input",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_response(
            model=model,
            input=input,
            stream=stream,
            background=background,
            tools=tools,
            previous_response_id=previous_response_id,
            include=include,
            request_options=request_options,
        )
        return _response.data
