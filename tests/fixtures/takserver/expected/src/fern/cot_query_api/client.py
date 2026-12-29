

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_response_list_cot_search import ApiResponseListCotSearch
from .raw_client import AsyncRawCotQueryApiClient, RawCotQueryApiClient


class CotQueryApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCotQueryApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCotQueryApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCotQueryApiClient
        """
        return self._raw_client

    def get_all_searches(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseListCotSearch:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListCotSearch
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.cot_query_api.get_all_searches()
        """
        _response = self._raw_client.get_all_searches(request_options=request_options)
        return _response.data

    def get_search(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListCotSearch:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListCotSearch
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.cot_query_api.get_search(
            id="id",
        )
        """
        _response = self._raw_client.get_search(id, request_options=request_options)
        return _response.data

    def get_date(self, *, request_options: typing.Optional[RequestOptions] = None) -> dt.datetime:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        dt.datetime
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.cot_query_api.get_date()
        """
        _response = self._raw_client.get_date(request_options=request_options)
        return _response.data


class AsyncCotQueryApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCotQueryApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCotQueryApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCotQueryApiClient
        """
        return self._raw_client

    async def get_all_searches(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListCotSearch:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListCotSearch
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.cot_query_api.get_all_searches()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_searches(request_options=request_options)
        return _response.data

    async def get_search(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseListCotSearch:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseListCotSearch
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.cot_query_api.get_search(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_search(id, request_options=request_options)
        return _response.data

    async def get_date(self, *, request_options: typing.Optional[RequestOptions] = None) -> dt.datetime:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        dt.datetime
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.cot_query_api.get_date()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_date(request_options=request_options)
        return _response.data
