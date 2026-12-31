

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawSearchClient, RawSearchClient
from .types.post_api_search_response import PostApiSearchResponse


OMIT = typing.cast(typing.Any, ...)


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

    def resolve_app_names_to_app_store_candidates(
        self,
        *,
        name: str,
        country: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostApiSearchResponse:
        """
        Hits Apple's iTunes Search API and ranks the results.

        Parameters
        ----------
        name : str

        country : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostApiSearchResponse
            Ranked list of matches.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.search.resolve_app_names_to_app_store_candidates(
            name="spotify",
        )
        """
        _response = self._raw_client.resolve_app_names_to_app_store_candidates(
            name=name, country=country, request_options=request_options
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

    async def resolve_app_names_to_app_store_candidates(
        self,
        *,
        name: str,
        country: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostApiSearchResponse:
        """
        Hits Apple's iTunes Search API and ranks the results.

        Parameters
        ----------
        name : str

        country : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostApiSearchResponse
            Ranked list of matches.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.search.resolve_app_names_to_app_store_candidates(
                name="spotify",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resolve_app_names_to_app_store_candidates(
            name=name, country=country, request_options=request_options
        )
        return _response.data
