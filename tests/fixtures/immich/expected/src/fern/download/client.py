

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.download_response_dto import DownloadResponseDto
from .raw_client import AsyncRawDownloadClient, RawDownloadClient


OMIT = typing.cast(typing.Any, ...)


class DownloadClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDownloadClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDownloadClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDownloadClient
        """
        return self._raw_client

    def archive(
        self,
        *,
        asset_ids: typing.Sequence[str],
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        archive_name: typing.Optional[str] = OMIT,
        edited: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
        """
        Download a ZIP archive containing the specified assets. The assets must have been previously requested via the "getDownloadInfo" endpoint.

        Parameters
        ----------
        asset_ids : typing.Sequence[str]
            Asset IDs

        key : typing.Optional[str]

        slug : typing.Optional[str]

        archive_name : typing.Optional[str]
            The name of the archive to download, without extension

        edited : typing.Optional[bool]
            Download edited asset if available

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]

        """
        with self._raw_client.archive(
            asset_ids=asset_ids,
            key=key,
            slug=slug,
            archive_name=archive_name,
            edited=edited,
            request_options=request_options,
        ) as r:
            yield from r.data

    def get_download_info(
        self,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        album_id: typing.Optional[str] = OMIT,
        archive_size: typing.Optional[int] = OMIT,
        asset_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DownloadResponseDto:
        """
        Retrieve information about how to request a download for the specified assets or album. The response includes groups of assets that can be downloaded together.

        Parameters
        ----------
        key : typing.Optional[str]

        slug : typing.Optional[str]

        album_id : typing.Optional[str]
            Album ID to download

        archive_size : typing.Optional[int]
            Archive size limit in bytes

        asset_ids : typing.Optional[typing.Sequence[str]]
            Asset IDs to download

        user_id : typing.Optional[str]
            User ID to download assets from

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DownloadResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.download.get_download_info()
        """
        _response = self._raw_client.get_download_info(
            key=key,
            slug=slug,
            album_id=album_id,
            archive_size=archive_size,
            asset_ids=asset_ids,
            user_id=user_id,
            request_options=request_options,
        )
        return _response.data


class AsyncDownloadClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDownloadClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDownloadClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDownloadClient
        """
        return self._raw_client

    async def archive(
        self,
        *,
        asset_ids: typing.Sequence[str],
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        archive_name: typing.Optional[str] = OMIT,
        edited: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
        """
        Download a ZIP archive containing the specified assets. The assets must have been previously requested via the "getDownloadInfo" endpoint.

        Parameters
        ----------
        asset_ids : typing.Sequence[str]
            Asset IDs

        key : typing.Optional[str]

        slug : typing.Optional[str]

        archive_name : typing.Optional[str]
            The name of the archive to download, without extension

        edited : typing.Optional[bool]
            Download edited asset if available

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]

        """
        async with self._raw_client.archive(
            asset_ids=asset_ids,
            key=key,
            slug=slug,
            archive_name=archive_name,
            edited=edited,
            request_options=request_options,
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_download_info(
        self,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        album_id: typing.Optional[str] = OMIT,
        archive_size: typing.Optional[int] = OMIT,
        asset_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DownloadResponseDto:
        """
        Retrieve information about how to request a download for the specified assets or album. The response includes groups of assets that can be downloaded together.

        Parameters
        ----------
        key : typing.Optional[str]

        slug : typing.Optional[str]

        album_id : typing.Optional[str]
            Album ID to download

        archive_size : typing.Optional[int]
            Archive size limit in bytes

        asset_ids : typing.Optional[typing.Sequence[str]]
            Asset IDs to download

        user_id : typing.Optional[str]
            User ID to download assets from

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DownloadResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.download.get_download_info()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_download_info(
            key=key,
            slug=slug,
            album_id=album_id,
            archive_size=archive_size,
            asset_ids=asset_ids,
            user_id=user_id,
            request_options=request_options,
        )
        return _response.data
