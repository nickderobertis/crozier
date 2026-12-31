

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.cover_url import CoverUrl
from ..types.report_lines import ReportLines
from .raw_client import AsyncRawCoversClient, RawCoversClient


OMIT = typing.cast(typing.Any, ...)


class CoversClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCoversClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCoversClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCoversClient
        """
        return self._raw_client

    def add_cover(
        self, id: str, *, request: CoverUrl, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Parameters
        ----------
        id : str

        request : CoverUrl

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            The image
        """
        with self._raw_client.add_cover(id, request=request, request_options=request_options) as r:
            yield from r.data

    def write_report(self, *, request: ReportLines, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request : ReportLines

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            The report

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.covers.write_report(
            request=["string", "string"],
        )
        """
        _response = self._raw_client.write_report(request=request, request_options=request_options)
        return _response.data


class AsyncCoversClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCoversClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCoversClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCoversClient
        """
        return self._raw_client

    async def add_cover(
        self, id: str, *, request: CoverUrl, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Parameters
        ----------
        id : str

        request : CoverUrl

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            The image
        """
        async with self._raw_client.add_cover(id, request=request, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def write_report(
        self, *, request: ReportLines, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        request : ReportLines

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            The report

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.covers.write_report(
                request=["string", "string"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.write_report(request=request, request_options=request_options)
        return _response.data
