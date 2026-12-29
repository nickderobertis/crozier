

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.discord_v1list_images_response import DiscordV1ListImagesResponse
from ..types.discord_v1list_messages_response import DiscordV1ListMessagesResponse
from ..types.google_protobuf_empty import GoogleProtobufEmpty
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawDiscordserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def listimages(
        self,
        channel_id: str,
        *,
        limit: typing.Optional[int] = None,
        before: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DiscordV1ListImagesResponse]:
        """
        Lists image attachments from a Discord channel.

         Aggregates messages until the requested number of images is collected.

         Errors:
           - INVALID_ARGUMENT (400): missing channel_id or invalid limit
           - INTERNAL (500): Discord API error or JSON decode failure

        Parameters
        ----------
        channel_id : str
            Discord channel ID.

        limit : typing.Optional[int]
            Maximum number of images. Allowed range: [1, 100].

        before : typing.Optional[str]
            Message ID to fetch before (for pagination).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DiscordV1ListImagesResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/discord/channels/{encode_path_param(channel_id)}/images",
            method="GET",
            params={
                "limit": limit,
                "before": before,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DiscordV1ListImagesResponse,
                    parse_obj_as(
                        type_=DiscordV1ListImagesResponse,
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

    def listmessages(
        self,
        channel_id: str,
        *,
        limit: typing.Optional[int] = None,
        before: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DiscordV1ListMessagesResponse]:
        """
        Lists messages from a Discord channel.

         Returns cleaned Markdown text, resolved emojis, and derived message type.

         Errors:
           - INVALID_ARGUMENT (400): missing channel_id or invalid limit
           - INTERNAL (500): Discord API error or JSON decode failure

        Parameters
        ----------
        channel_id : str
            Discord channel ID.

        limit : typing.Optional[int]
            Maximum number of messages. Allowed range: [1, 100].

        before : typing.Optional[str]
            Message ID to fetch before (for pagination).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DiscordV1ListMessagesResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/discord/channels/{encode_path_param(channel_id)}/messages",
            method="GET",
            params={
                "limit": limit,
                "before": before,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DiscordV1ListMessagesResponse,
                    parse_obj_as(
                        type_=DiscordV1ListMessagesResponse,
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

    def sendnews(
        self,
        *,
        title: str,
        content: str,
        news_url: str,
        preview_url: typing.Optional[str] = OMIT,
        author: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleProtobufEmpty]:
        """
        Sends a news embed to the configured Discord webhook.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): missing news:create scope
           - INVALID_ARGUMENT (400): missing required fields
           - INTERNAL (500): webhook request failed

        Parameters
        ----------
        title : str

        content : str

        news_url : str

        preview_url : typing.Optional[str]

        author : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleProtobufEmpty]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/discord/news",
            method="POST",
            json={
                "title": title,
                "content": content,
                "preview_url": preview_url,
                "news_url": news_url,
                "author": author,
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
                    GoogleProtobufEmpty,
                    parse_obj_as(
                        type_=GoogleProtobufEmpty,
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


class AsyncRawDiscordserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def listimages(
        self,
        channel_id: str,
        *,
        limit: typing.Optional[int] = None,
        before: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DiscordV1ListImagesResponse]:
        """
        Lists image attachments from a Discord channel.

         Aggregates messages until the requested number of images is collected.

         Errors:
           - INVALID_ARGUMENT (400): missing channel_id or invalid limit
           - INTERNAL (500): Discord API error or JSON decode failure

        Parameters
        ----------
        channel_id : str
            Discord channel ID.

        limit : typing.Optional[int]
            Maximum number of images. Allowed range: [1, 100].

        before : typing.Optional[str]
            Message ID to fetch before (for pagination).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DiscordV1ListImagesResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/discord/channels/{encode_path_param(channel_id)}/images",
            method="GET",
            params={
                "limit": limit,
                "before": before,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DiscordV1ListImagesResponse,
                    parse_obj_as(
                        type_=DiscordV1ListImagesResponse,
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

    async def listmessages(
        self,
        channel_id: str,
        *,
        limit: typing.Optional[int] = None,
        before: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DiscordV1ListMessagesResponse]:
        """
        Lists messages from a Discord channel.

         Returns cleaned Markdown text, resolved emojis, and derived message type.

         Errors:
           - INVALID_ARGUMENT (400): missing channel_id or invalid limit
           - INTERNAL (500): Discord API error or JSON decode failure

        Parameters
        ----------
        channel_id : str
            Discord channel ID.

        limit : typing.Optional[int]
            Maximum number of messages. Allowed range: [1, 100].

        before : typing.Optional[str]
            Message ID to fetch before (for pagination).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DiscordV1ListMessagesResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/discord/channels/{encode_path_param(channel_id)}/messages",
            method="GET",
            params={
                "limit": limit,
                "before": before,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DiscordV1ListMessagesResponse,
                    parse_obj_as(
                        type_=DiscordV1ListMessagesResponse,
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

    async def sendnews(
        self,
        *,
        title: str,
        content: str,
        news_url: str,
        preview_url: typing.Optional[str] = OMIT,
        author: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleProtobufEmpty]:
        """
        Sends a news embed to the configured Discord webhook.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): missing news:create scope
           - INVALID_ARGUMENT (400): missing required fields
           - INTERNAL (500): webhook request failed

        Parameters
        ----------
        title : str

        content : str

        news_url : str

        preview_url : typing.Optional[str]

        author : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleProtobufEmpty]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/discord/news",
            method="POST",
            json={
                "title": title,
                "content": content,
                "preview_url": preview_url,
                "news_url": news_url,
                "author": author,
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
                    GoogleProtobufEmpty,
                    parse_obj_as(
                        type_=GoogleProtobufEmpty,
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
