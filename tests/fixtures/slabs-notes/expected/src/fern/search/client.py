

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.note import Note
from .raw_client import AsyncRawSearchClient, RawSearchClient


class SearchClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSearchClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSearchClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSearchClient
        """
        return self._raw_client

    def full_text_search(self, *, q: str, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Note]:
        """
        Searches across note titles, content, and tags. Excludes trashed notes.

        Parameters
        ----------
        q : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Note]
            Matching notes

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.search.full_text_search(
            q="q",
        )
        """
        _response = self._raw_client.full_text_search(q=q, request_options=request_options)
        return _response.data


class AsyncSearchClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSearchClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSearchClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSearchClient
        """
        return self._raw_client

    async def full_text_search(
        self, *, q: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Note]:
        """
        Searches across note titles, content, and tags. Excludes trashed notes.

        Parameters
        ----------
        q : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Note]
            Matching notes

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.search.full_text_search(
                q="q",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.full_text_search(q=q, request_options=request_options)
        return _response.data
