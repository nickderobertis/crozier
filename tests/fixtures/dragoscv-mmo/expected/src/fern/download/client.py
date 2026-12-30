

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawDownloadClient, RawDownloadClient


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

    def file(
        self, file_path: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Parameters
        ----------
        file_path : str
            URL-encoded absolute path (Express 5 splat).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            File bytes

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.download.file(
            file_path="filePath",
        )
        """
        with self._raw_client.file(file_path, request_options=request_options) as r:
            yield from r.data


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

    async def file(
        self, file_path: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Parameters
        ----------
        file_path : str
            URL-encoded absolute path (Express 5 splat).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            File bytes

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.download.file(
                file_path="filePath",
            )


        asyncio.run(main())
        """
        async with self._raw_client.file(file_path, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk
