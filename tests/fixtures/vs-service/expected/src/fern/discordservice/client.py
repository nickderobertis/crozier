

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.discord_v1list_images_response import DiscordV1ListImagesResponse
from ..types.discord_v1list_messages_response import DiscordV1ListMessagesResponse
from ..types.google_protobuf_empty import GoogleProtobufEmpty
from .raw_client import AsyncRawDiscordserviceClient, RawDiscordserviceClient


OMIT = typing.cast(typing.Any, ...)


class DiscordserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDiscordserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDiscordserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDiscordserviceClient
        """
        return self._raw_client

    def listimages(
        self,
        channel_id: str,
        *,
        limit: typing.Optional[int] = None,
        before: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DiscordV1ListImagesResponse:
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
        DiscordV1ListImagesResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.discordservice.listimages(
            channel_id="channel_id",
        )
        """
        _response = self._raw_client.listimages(channel_id, limit=limit, before=before, request_options=request_options)
        return _response.data

    def listmessages(
        self,
        channel_id: str,
        *,
        limit: typing.Optional[int] = None,
        before: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DiscordV1ListMessagesResponse:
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
        DiscordV1ListMessagesResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.discordservice.listmessages(
            channel_id="channel_id",
        )
        """
        _response = self._raw_client.listmessages(
            channel_id, limit=limit, before=before, request_options=request_options
        )
        return _response.data

    def sendnews(
        self,
        *,
        title: str,
        content: str,
        news_url: str,
        preview_url: typing.Optional[str] = OMIT,
        author: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GoogleProtobufEmpty:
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
        GoogleProtobufEmpty
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.discordservice.sendnews(
            title="title",
            content="content",
            news_url="news_url",
        )
        """
        _response = self._raw_client.sendnews(
            title=title,
            content=content,
            news_url=news_url,
            preview_url=preview_url,
            author=author,
            request_options=request_options,
        )
        return _response.data


class AsyncDiscordserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDiscordserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDiscordserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDiscordserviceClient
        """
        return self._raw_client

    async def listimages(
        self,
        channel_id: str,
        *,
        limit: typing.Optional[int] = None,
        before: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DiscordV1ListImagesResponse:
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
        DiscordV1ListImagesResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.discordservice.listimages(
                channel_id="channel_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.listimages(
            channel_id, limit=limit, before=before, request_options=request_options
        )
        return _response.data

    async def listmessages(
        self,
        channel_id: str,
        *,
        limit: typing.Optional[int] = None,
        before: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DiscordV1ListMessagesResponse:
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
        DiscordV1ListMessagesResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.discordservice.listmessages(
                channel_id="channel_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.listmessages(
            channel_id, limit=limit, before=before, request_options=request_options
        )
        return _response.data

    async def sendnews(
        self,
        *,
        title: str,
        content: str,
        news_url: str,
        preview_url: typing.Optional[str] = OMIT,
        author: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GoogleProtobufEmpty:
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
        GoogleProtobufEmpty
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.discordservice.sendnews(
                title="title",
                content="content",
                news_url="news_url",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sendnews(
            title=title,
            content=content,
            news_url=news_url,
            preview_url=preview_url,
            author=author,
            request_options=request_options,
        )
        return _response.data
