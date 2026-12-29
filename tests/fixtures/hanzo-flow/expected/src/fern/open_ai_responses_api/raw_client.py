

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.http_validation_error import HttpValidationError
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawOpenAiResponsesApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> HttpResponse[typing.Any]:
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
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/responses",
            method="POST",
            json={
                "model": model,
                "input": input,
                "stream": stream,
                "background": background,
                "tools": tools,
                "previous_response_id": previous_response_id,
                "include": include,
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


class AsyncRawOpenAiResponsesApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> AsyncHttpResponse[typing.Any]:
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
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/responses",
            method="POST",
            json={
                "model": model,
                "input": input,
                "stream": stream,
                "background": background,
                "tools": tools,
                "previous_response_id": previous_response_id,
                "include": include,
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
