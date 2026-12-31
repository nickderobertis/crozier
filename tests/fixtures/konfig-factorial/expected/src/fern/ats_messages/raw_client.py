

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.ats_message import AtsMessage
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawAtsMessagesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_all_ats_messages(
        self, *, conversation_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[AtsMessage]]:
        """
        Get all ATS Messages

        Parameters
        ----------
        conversation_id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[AtsMessage]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/ats/messages",
            method="GET",
            params={
                "conversation_id": conversation_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AtsMessage],
                    parse_obj_as(
                        type_=typing.List[AtsMessage],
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

    def creates_an_ats_messsage(
        self, *, job_application_id: int, content: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[AtsMessage]:
        """
        This endpoint allows you create and store Ats Messages in Factorial, while using your own user interface to display them.

        Parameters
        ----------
        job_application_id : int

        content : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AtsMessage]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/ats/messages",
            method="POST",
            json={
                "job_application_id": job_application_id,
                "content": content,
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
                    AtsMessage,
                    parse_obj_as(
                        type_=AtsMessage,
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


class AsyncRawAtsMessagesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_all_ats_messages(
        self, *, conversation_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[AtsMessage]]:
        """
        Get all ATS Messages

        Parameters
        ----------
        conversation_id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[AtsMessage]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/ats/messages",
            method="GET",
            params={
                "conversation_id": conversation_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AtsMessage],
                    parse_obj_as(
                        type_=typing.List[AtsMessage],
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

    async def creates_an_ats_messsage(
        self, *, job_application_id: int, content: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AtsMessage]:
        """
        This endpoint allows you create and store Ats Messages in Factorial, while using your own user interface to display them.

        Parameters
        ----------
        job_application_id : int

        content : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AtsMessage]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/ats/messages",
            method="POST",
            json={
                "job_application_id": job_application_id,
                "content": content,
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
                    AtsMessage,
                    parse_obj_as(
                        type_=AtsMessage,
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
