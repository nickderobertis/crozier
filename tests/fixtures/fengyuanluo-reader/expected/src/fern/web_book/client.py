

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.search_response import SearchResponse
from .raw_client import AsyncRawWebBookClient, RawWebBookClient


OMIT = typing.cast(typing.Any, ...)


class WebBookClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWebBookClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWebBookClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWebBookClient
        """
        return self._raw_client

    def search_books(
        self,
        *,
        keyword: str,
        page: typing.Optional[int] = OMIT,
        source_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        group: typing.Optional[str] = OMIT,
        enabled_only: typing.Optional[bool] = OMIT,
        precision: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SearchResponse:
        """
        Parameters
        ----------
        keyword : str

        page : typing.Optional[int]

        source_ids : typing.Optional[typing.Sequence[str]]

        group : typing.Optional[str]

        enabled_only : typing.Optional[bool]

        precision : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SearchResponse
            Search results and source warnings.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.web_book.search_books(
            keyword="斗破苍穹",
            page=1,
            source_ids=["src_qidian"],
            enabled_only=True,
            precision=False,
        )
        """
        _response = self._raw_client.search_books(
            keyword=keyword,
            page=page,
            source_ids=source_ids,
            group=group,
            enabled_only=enabled_only,
            precision=precision,
            request_options=request_options,
        )
        return _response.data

    def discover_books(
        self,
        *,
        source_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        group: typing.Optional[str] = OMIT,
        discovery_url: typing.Optional[str] = OMIT,
        page: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SearchResponse:
        """
        Parameters
        ----------
        source_ids : typing.Optional[typing.Sequence[str]]

        group : typing.Optional[str]

        discovery_url : typing.Optional[str]
            Explicit discovery URL or category URL. If omitted, the source exploreUrl is used.

        page : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SearchResponse
            Discovery results and source warnings.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.web_book.discover_books()
        """
        _response = self._raw_client.discover_books(
            source_ids=source_ids, group=group, discovery_url=discovery_url, page=page, request_options=request_options
        )
        return _response.data


class AsyncWebBookClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWebBookClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWebBookClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWebBookClient
        """
        return self._raw_client

    async def search_books(
        self,
        *,
        keyword: str,
        page: typing.Optional[int] = OMIT,
        source_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        group: typing.Optional[str] = OMIT,
        enabled_only: typing.Optional[bool] = OMIT,
        precision: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SearchResponse:
        """
        Parameters
        ----------
        keyword : str

        page : typing.Optional[int]

        source_ids : typing.Optional[typing.Sequence[str]]

        group : typing.Optional[str]

        enabled_only : typing.Optional[bool]

        precision : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SearchResponse
            Search results and source warnings.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.web_book.search_books(
                keyword="斗破苍穹",
                page=1,
                source_ids=["src_qidian"],
                enabled_only=True,
                precision=False,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.search_books(
            keyword=keyword,
            page=page,
            source_ids=source_ids,
            group=group,
            enabled_only=enabled_only,
            precision=precision,
            request_options=request_options,
        )
        return _response.data

    async def discover_books(
        self,
        *,
        source_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        group: typing.Optional[str] = OMIT,
        discovery_url: typing.Optional[str] = OMIT,
        page: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SearchResponse:
        """
        Parameters
        ----------
        source_ids : typing.Optional[typing.Sequence[str]]

        group : typing.Optional[str]

        discovery_url : typing.Optional[str]
            Explicit discovery URL or category URL. If omitted, the source exploreUrl is used.

        page : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SearchResponse
            Discovery results and source warnings.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.web_book.discover_books()


        asyncio.run(main())
        """
        _response = await self._raw_client.discover_books(
            source_ids=source_ids, group=group, discovery_url=discovery_url, page=page, request_options=request_options
        )
        return _response.data
