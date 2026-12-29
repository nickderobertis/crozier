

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
from ..errors.bad_gateway_error import BadGatewayError
from ..errors.not_found_error import NotFoundError
from ..errors.service_unavailable_error import ServiceUnavailableError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.error_get import ErrorGet
from ..types.input_message import InputMessage
from ..types.response_object import ResponseObject
from ..types.text_param import TextParam
from .types.create_response_request_model import CreateResponseRequestModel
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawResponsesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def create_response(
        self,
        *,
        background: bool,
        input: typing.Sequence[InputMessage],
        model: CreateResponseRequestModel,
        temperature: float,
        metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        stream: typing.Optional[bool] = OMIT,
        text: typing.Optional[TextParam] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ResponseObject]:
        """
        Creates a model response (OpenAI Responses API compatible)

        New in *version 0.13.2*

        Added in *version 0.16.2*: `stream` field: when true, relays the answer as server-sent events instead of a background job

        Parameters
        ----------
        background : bool

        input : typing.Sequence[InputMessage]

        model : CreateResponseRequestModel

        temperature : float

        metadata : typing.Optional[typing.Dict[str, typing.Optional[str]]]

        stream : typing.Optional[bool]

        text : typing.Optional[TextParam]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResponseObject]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v0/responses",
            method="POST",
            json={
                "background": background,
                "input": convert_and_respect_annotation_metadata(
                    object_=input, annotation=typing.Sequence[InputMessage], direction="write"
                ),
                "metadata": metadata,
                "model": model,
                "stream": stream,
                "temperature": temperature,
                "text": convert_and_respect_annotation_metadata(object_=text, annotation=TextParam, direction="write"),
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
                    ResponseObject,
                    parse_obj_as(
                        type_=ResponseObject,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 502:
                raise BadGatewayError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorGet,
                        parse_obj_as(
                            type_=ErrorGet,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorGet,
                        parse_obj_as(
                            type_=ErrorGet,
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

    def get_response(
        self, response_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ResponseObject]:
        """
        Retrieves a model response by ID. Use to poll status of background responses (OpenAI Responses API compatible)

        New in *version 0.13.2*

        Parameters
        ----------
        response_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResponseObject]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v0/responses/{encode_path_param(response_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseObject,
                    parse_obj_as(
                        type_=ResponseObject,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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


class AsyncRawResponsesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def create_response(
        self,
        *,
        background: bool,
        input: typing.Sequence[InputMessage],
        model: CreateResponseRequestModel,
        temperature: float,
        metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = OMIT,
        stream: typing.Optional[bool] = OMIT,
        text: typing.Optional[TextParam] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ResponseObject]:
        """
        Creates a model response (OpenAI Responses API compatible)

        New in *version 0.13.2*

        Added in *version 0.16.2*: `stream` field: when true, relays the answer as server-sent events instead of a background job

        Parameters
        ----------
        background : bool

        input : typing.Sequence[InputMessage]

        model : CreateResponseRequestModel

        temperature : float

        metadata : typing.Optional[typing.Dict[str, typing.Optional[str]]]

        stream : typing.Optional[bool]

        text : typing.Optional[TextParam]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResponseObject]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v0/responses",
            method="POST",
            json={
                "background": background,
                "input": convert_and_respect_annotation_metadata(
                    object_=input, annotation=typing.Sequence[InputMessage], direction="write"
                ),
                "metadata": metadata,
                "model": model,
                "stream": stream,
                "temperature": temperature,
                "text": convert_and_respect_annotation_metadata(object_=text, annotation=TextParam, direction="write"),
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
                    ResponseObject,
                    parse_obj_as(
                        type_=ResponseObject,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 502:
                raise BadGatewayError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorGet,
                        parse_obj_as(
                            type_=ErrorGet,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorGet,
                        parse_obj_as(
                            type_=ErrorGet,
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

    async def get_response(
        self, response_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ResponseObject]:
        """
        Retrieves a model response by ID. Use to poll status of background responses (OpenAI Responses API compatible)

        New in *version 0.13.2*

        Parameters
        ----------
        response_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResponseObject]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v0/responses/{encode_path_param(response_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseObject,
                    parse_obj_as(
                        type_=ResponseObject,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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
