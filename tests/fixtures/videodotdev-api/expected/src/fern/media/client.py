

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.media import Media
from ..types.media_types import MediaTypes
from ..types.source_media_url import SourceMediaUrl
from ..types.webhook import Webhook
from .raw_client import AsyncRawMediaClient, RawMediaClient
from .types.import_media_response import ImportMediaResponse


OMIT = typing.cast(typing.Any, ...)


class MediaClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMediaClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMediaClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMediaClient
        """
        return self._raw_client

    def import_media(
        self,
        *,
        source_media_url: SourceMediaUrl,
        type: MediaTypes,
        webhook: typing.Optional[Webhook] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ImportMediaResponse:
        """
        Import external media `video | audio | image`

        Parameters
        ----------
        source_media_url : SourceMediaUrl

        type : MediaTypes

        webhook : typing.Optional[Webhook]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ImportMediaResponse
            Media import initiated successfully

        Examples
        --------
        from fern import FernApi, MediaTypes

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.media.import_media(
            source_media_url="https://external.media/media.mp4",
            type=MediaTypes.VIDEO,
        )
        """
        _response = self._raw_client.import_media(
            source_media_url=source_media_url, type=type, webhook=webhook, request_options=request_options
        )
        return _response.data

    def get_media(self, media_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Media:
        """
        Get media by media_id

        Parameters
        ----------
        media_id : str
            ID of media to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Media
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.media.get_media(
            media_id="media_id",
        )
        """
        _response = self._raw_client.get_media(media_id, request_options=request_options)
        return _response.data


class AsyncMediaClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMediaClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMediaClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMediaClient
        """
        return self._raw_client

    async def import_media(
        self,
        *,
        source_media_url: SourceMediaUrl,
        type: MediaTypes,
        webhook: typing.Optional[Webhook] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ImportMediaResponse:
        """
        Import external media `video | audio | image`

        Parameters
        ----------
        source_media_url : SourceMediaUrl

        type : MediaTypes

        webhook : typing.Optional[Webhook]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ImportMediaResponse
            Media import initiated successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, MediaTypes

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.media.import_media(
                source_media_url="https://external.media/media.mp4",
                type=MediaTypes.VIDEO,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.import_media(
            source_media_url=source_media_url, type=type, webhook=webhook, request_options=request_options
        )
        return _response.data

    async def get_media(self, media_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Media:
        """
        Get media by media_id

        Parameters
        ----------
        media_id : str
            ID of media to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Media
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.media.get_media(
                media_id="media_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_media(media_id, request_options=request_options)
        return _response.data
