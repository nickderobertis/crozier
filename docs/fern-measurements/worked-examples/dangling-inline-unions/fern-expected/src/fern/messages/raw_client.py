

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..types.message import Message
from ..types.message_attachment import MessageAttachment
from ..types.message_content import MessageContent
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawMessagesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def send_message(
        self,
        *,
        role: str,
        content: typing.Optional[MessageContent] = OMIT,
        attachment: typing.Optional[MessageAttachment] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Message]:
        """
        Parameters
        ----------
        role : str

        content : typing.Optional[MessageContent]

        attachment : typing.Optional[MessageAttachment]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Message]
            echoed
        """
        _response = self._client_wrapper.httpx_client.request(
            "messages",
            method="POST",
            json={
                "role": role,
                "content": convert_and_respect_annotation_metadata(
                    object_=content, annotation=MessageContent, direction="write"
                ),
                "attachment": convert_and_respect_annotation_metadata(
                    object_=attachment, annotation=MessageAttachment, direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Message,
                    parse_obj_as(
                        type_=Message,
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


class AsyncRawMessagesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def send_message(
        self,
        *,
        role: str,
        content: typing.Optional[MessageContent] = OMIT,
        attachment: typing.Optional[MessageAttachment] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Message]:
        """
        Parameters
        ----------
        role : str

        content : typing.Optional[MessageContent]

        attachment : typing.Optional[MessageAttachment]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Message]
            echoed
        """
        _response = await self._client_wrapper.httpx_client.request(
            "messages",
            method="POST",
            json={
                "role": role,
                "content": convert_and_respect_annotation_metadata(
                    object_=content, annotation=MessageContent, direction="write"
                ),
                "attachment": convert_and_respect_annotation_metadata(
                    object_=attachment, annotation=MessageAttachment, direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Message,
                    parse_obj_as(
                        type_=Message,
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
