

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.not_found_error import NotFoundError
from ..types.chat import Chat
from ..types.message import Message
from .types.eighty_f95aa2668fb1ac5ea02e4e625b68cf_response import EightyF95Aa2668Fb1Ac5Ea02E4E625B68CfResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawChatClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def _80f95aa2668fb1ac5ea02e4e625b68cf(
        self,
        *,
        chat_id: typing.Optional[int] = OMIT,
        recipient_user_id: typing.Optional[int] = OMIT,
        content: typing.Optional[str] = OMIT,
        parent_message_id: typing.Optional[int] = OMIT,
        task_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[EightyF95Aa2668Fb1Ac5Ea02E4E625B68CfResponse]:
        """
        Parameters
        ----------
        chat_id : typing.Optional[int]
            ID of the chat to send the message to

        recipient_user_id : typing.Optional[int]
            ID of the user to send the message to

        content : typing.Optional[str]

        parent_message_id : typing.Optional[int]
            ID of the parent message if replying to a message

        task_id : typing.Optional[int]
            ID of the task to attach to the message

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EightyF95Aa2668Fb1Ac5Ea02E4E625B68CfResponse]
            Message sent successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "chat/send-message",
            method="POST",
            json={
                "chat_id": chat_id,
                "recipient_user_id": recipient_user_id,
                "content": content,
                "parent_message_id": parent_message_id,
                "task_id": task_id,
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
                    EightyF95Aa2668Fb1Ac5Ea02E4E625B68CfResponse,
                    parse_obj_as(
                        type_=EightyF95Aa2668Fb1Ac5Ea02E4E625B68CfResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def _310b7b56d3eb853433663fab180034c9(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[Chat]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Chat]]
            List of chats
        """
        _response = self._client_wrapper.httpx_client.request(
            "chats",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Chat],
                    parse_obj_as(
                        type_=typing.List[Chat],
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

    def a8b985f8d6e25824569e0fe3c276f111(
        self,
        chat_id: int,
        *,
        last_message_id: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[Message]]:
        """
        Parameters
        ----------
        chat_id : int

        last_message_id : typing.Optional[int]
            ID of the last loaded message

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Message]]
            List of messages
        """
        _response = self._client_wrapper.httpx_client.request(
            f"chats/{encode_path_param(chat_id)}/messages",
            method="GET",
            params={
                "last_message_id": last_message_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Message],
                    parse_obj_as(
                        type_=typing.List[Message],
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

    async def _80f95aa2668fb1ac5ea02e4e625b68cf(
        self,
        *,
        chat_id: typing.Optional[int] = OMIT,
        recipient_user_id: typing.Optional[int] = OMIT,
        content: typing.Optional[str] = OMIT,
        parent_message_id: typing.Optional[int] = OMIT,
        task_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[EightyF95Aa2668Fb1Ac5Ea02E4E625B68CfResponse]:
        """
        Parameters
        ----------
        chat_id : typing.Optional[int]
            ID of the chat to send the message to

        recipient_user_id : typing.Optional[int]
            ID of the user to send the message to

        content : typing.Optional[str]

        parent_message_id : typing.Optional[int]
            ID of the parent message if replying to a message

        task_id : typing.Optional[int]
            ID of the task to attach to the message

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EightyF95Aa2668Fb1Ac5Ea02E4E625B68CfResponse]
            Message sent successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "chat/send-message",
            method="POST",
            json={
                "chat_id": chat_id,
                "recipient_user_id": recipient_user_id,
                "content": content,
                "parent_message_id": parent_message_id,
                "task_id": task_id,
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
                    EightyF95Aa2668Fb1Ac5Ea02E4E625B68CfResponse,
                    parse_obj_as(
                        type_=EightyF95Aa2668Fb1Ac5Ea02E4E625B68CfResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def _310b7b56d3eb853433663fab180034c9(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[Chat]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Chat]]
            List of chats
        """
        _response = await self._client_wrapper.httpx_client.request(
            "chats",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Chat],
                    parse_obj_as(
                        type_=typing.List[Chat],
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

    async def a8b985f8d6e25824569e0fe3c276f111(
        self,
        chat_id: int,
        *,
        last_message_id: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[Message]]:
        """
        Parameters
        ----------
        chat_id : int

        last_message_id : typing.Optional[int]
            ID of the last loaded message

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Message]]
            List of messages
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"chats/{encode_path_param(chat_id)}/messages",
            method="GET",
            params={
                "last_message_id": last_message_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Message],
                    parse_obj_as(
                        type_=typing.List[Message],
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
