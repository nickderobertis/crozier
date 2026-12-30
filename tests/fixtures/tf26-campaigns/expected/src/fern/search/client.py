

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.search_response import SearchResponse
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

    def corpus(
        self,
        *,
        q: str,
        bank: typing.Optional[str] = None,
        doc_kind: typing.Optional[str] = None,
        source_type: typing.Optional[str] = None,
        audience: typing.Optional[str] = None,
        active_only: typing.Optional[bool] = None,
        k: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SearchResponse:
        """
        The passages most relevant to the query, each with an openable citation.

        Parameters
        ----------
        q : str

        bank : typing.Optional[str]

        doc_kind : typing.Optional[str]
            campaign | product | fee | ...

        source_type : typing.Optional[str]
            web | pdf. Omitted searches both together -- the point of the single collection. Set it only to narrow.

        audience : typing.Optional[str]
            retail | corporate

        active_only : typing.Optional[bool]
            Hide expired campaigns. Leave on.

        k : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SearchResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.search.corpus(
            q="q",
        )
        """
        _response = self._raw_client.corpus(
            q=q,
            bank=bank,
            doc_kind=doc_kind,
            source_type=source_type,
            audience=audience,
            active_only=active_only,
            k=k,
            request_options=request_options,
        )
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

    async def corpus(
        self,
        *,
        q: str,
        bank: typing.Optional[str] = None,
        doc_kind: typing.Optional[str] = None,
        source_type: typing.Optional[str] = None,
        audience: typing.Optional[str] = None,
        active_only: typing.Optional[bool] = None,
        k: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SearchResponse:
        """
        The passages most relevant to the query, each with an openable citation.

        Parameters
        ----------
        q : str

        bank : typing.Optional[str]

        doc_kind : typing.Optional[str]
            campaign | product | fee | ...

        source_type : typing.Optional[str]
            web | pdf. Omitted searches both together -- the point of the single collection. Set it only to narrow.

        audience : typing.Optional[str]
            retail | corporate

        active_only : typing.Optional[bool]
            Hide expired campaigns. Leave on.

        k : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SearchResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.search.corpus(
                q="q",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.corpus(
            q=q,
            bank=bank,
            doc_kind=doc_kind,
            source_type=source_type,
            audience=audience,
            active_only=active_only,
            k=k,
            request_options=request_options,
        )
        return _response.data
