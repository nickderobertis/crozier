

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..types.message_response import MessageResponse
from .types.get_messages_request_origin import GetMessagesRequestOrigin
from .types.get_messages_request_sort import GetMessagesRequestSort
from .types.get_messages_response import GetMessagesResponse
from pydantic import ValidationError


class RawMessagesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_messages(
        self,
        *,
        sort: typing.Optional[GetMessagesRequestSort] = None,
        cursor: typing.Optional[int] = None,
        origin: typing.Optional[GetMessagesRequestOrigin] = None,
        user_id: typing.Optional[str] = None,
        source: typing.Optional[str] = None,
        payload_source: typing.Optional[str] = None,
        payload_method: typing.Optional[str] = None,
        payload_tool_name: typing.Optional[str] = None,
        payload_message_id: typing.Optional[str] = None,
        interceptor_id: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetMessagesResponse]:
        """
        Parameters
        ----------
        sort : typing.Optional[GetMessagesRequestSort]

        cursor : typing.Optional[int]

        origin : typing.Optional[GetMessagesRequestOrigin]

        user_id : typing.Optional[str]

        source : typing.Optional[str]

        payload_source : typing.Optional[str]

        payload_method : typing.Optional[str]

        payload_tool_name : typing.Optional[str]

        payload_message_id : typing.Optional[str]

        interceptor_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetMessagesResponse]
            Messages and pagination
        """
        _response = self._client_wrapper.httpx_client.request(
            "messages",
            method="GET",
            params={
                "sort": sort,
                "cursor": cursor,
                "origin": origin,
                "userId": user_id,
                "source": source,
                "payloadSource": payload_source,
                "payloadMethod": payload_method,
                "payloadToolName": payload_tool_name,
                "payloadMessageId": payload_message_id,
                "interceptorId": interceptor_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetMessagesResponse,
                    parse_obj_as(
                        type_=GetMessagesResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 500:
                raise InternalServerError(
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

    def get_message_by_id(
        self, message_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[MessageResponse]:
        """
        Parameters
        ----------
        message_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MessageResponse]
            Message detail
        """
        _response = self._client_wrapper.httpx_client.request(
            f"messages/{encode_path_param(message_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MessageResponse,
                    parse_obj_as(
                        type_=MessageResponse,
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
            if _response.status_code == 500:
                raise InternalServerError(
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


class AsyncRawMessagesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_messages(
        self,
        *,
        sort: typing.Optional[GetMessagesRequestSort] = None,
        cursor: typing.Optional[int] = None,
        origin: typing.Optional[GetMessagesRequestOrigin] = None,
        user_id: typing.Optional[str] = None,
        source: typing.Optional[str] = None,
        payload_source: typing.Optional[str] = None,
        payload_method: typing.Optional[str] = None,
        payload_tool_name: typing.Optional[str] = None,
        payload_message_id: typing.Optional[str] = None,
        interceptor_id: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetMessagesResponse]:
        """
        Parameters
        ----------
        sort : typing.Optional[GetMessagesRequestSort]

        cursor : typing.Optional[int]

        origin : typing.Optional[GetMessagesRequestOrigin]

        user_id : typing.Optional[str]

        source : typing.Optional[str]

        payload_source : typing.Optional[str]

        payload_method : typing.Optional[str]

        payload_tool_name : typing.Optional[str]

        payload_message_id : typing.Optional[str]

        interceptor_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetMessagesResponse]
            Messages and pagination
        """
        _response = await self._client_wrapper.httpx_client.request(
            "messages",
            method="GET",
            params={
                "sort": sort,
                "cursor": cursor,
                "origin": origin,
                "userId": user_id,
                "source": source,
                "payloadSource": payload_source,
                "payloadMethod": payload_method,
                "payloadToolName": payload_tool_name,
                "payloadMessageId": payload_message_id,
                "interceptorId": interceptor_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetMessagesResponse,
                    parse_obj_as(
                        type_=GetMessagesResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def get_message_by_id(
        self, message_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[MessageResponse]:
        """
        Parameters
        ----------
        message_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MessageResponse]
            Message detail
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"messages/{encode_path_param(message_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MessageResponse,
                    parse_obj_as(
                        type_=MessageResponse,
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
            if _response.status_code == 500:
                raise InternalServerError(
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
