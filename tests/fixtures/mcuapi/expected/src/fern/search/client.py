

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawSearchClient, RawSearchClient
from .types.get_api_v1search_request_type import GetApiV1SearchRequestType
from .types.get_api_v1search_response import GetApiV1SearchResponse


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

    def search_across_movies_tvshows_characters_and_people(
        self,
        *,
        q: str,
        type: typing.Optional[GetApiV1SearchRequestType] = None,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiV1SearchResponse:
        """
        Unified search over movies, tvshows, characters (name and alias), and people, ranked in Postgres by pg_trgm similarity() (typo-tolerant) then by title/name. Each hit carries the same full presented record and _links as its own resource endpoint, tagged with a type discriminator.

        Parameters
        ----------
        q : str
            Search text. Required.

        type : typing.Optional[GetApiV1SearchRequestType]
            Narrow to a single content type. Defaults to searching all four.

        page : typing.Optional[int]
            Page number for pagination

        limit : typing.Optional[int]
            Limit of items to return. Defaults to 10; values above 100 are capped at 100.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1SearchResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.search.search_across_movies_tvshows_characters_and_people(
            q="Iron Man",
            limit=10,
        )
        """
        _response = self._raw_client.search_across_movies_tvshows_characters_and_people(
            q=q, type=type, page=page, limit=limit, request_options=request_options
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

    async def search_across_movies_tvshows_characters_and_people(
        self,
        *,
        q: str,
        type: typing.Optional[GetApiV1SearchRequestType] = None,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiV1SearchResponse:
        """
        Unified search over movies, tvshows, characters (name and alias), and people, ranked in Postgres by pg_trgm similarity() (typo-tolerant) then by title/name. Each hit carries the same full presented record and _links as its own resource endpoint, tagged with a type discriminator.

        Parameters
        ----------
        q : str
            Search text. Required.

        type : typing.Optional[GetApiV1SearchRequestType]
            Narrow to a single content type. Defaults to searching all four.

        page : typing.Optional[int]
            Page number for pagination

        limit : typing.Optional[int]
            Limit of items to return. Defaults to 10; values above 100 are capped at 100.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1SearchResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.search.search_across_movies_tvshows_characters_and_people(
                q="Iron Man",
                limit=10,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.search_across_movies_tvshows_characters_and_people(
            q=q, type=type, page=page, limit=limit, request_options=request_options
        )
        return _response.data
