

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.stats import Stats
from .raw_client import AsyncRawStatsClient, RawStatsClient


class StatsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawStatsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawStatsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawStatsClient
        """
        return self._raw_client

    def get_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> Stats:
        """
        Returns proxy statistics and counters

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Stats
            Statistics

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.stats.get_stats()
        """
        _response = self._raw_client.get_stats(request_options=request_options)
        return _response.data

    def get_prometheus_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Returns metrics in Prometheus exposition format

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Prometheus metrics

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.stats.get_prometheus_stats()
        """
        _response = self._raw_client.get_prometheus_stats(request_options=request_options)
        return _response.data


class AsyncStatsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawStatsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawStatsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawStatsClient
        """
        return self._raw_client

    async def get_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> Stats:
        """
        Returns proxy statistics and counters

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Stats
            Statistics

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.stats.get_stats()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_stats(request_options=request_options)
        return _response.data

    async def get_prometheus_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Returns metrics in Prometheus exposition format

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Prometheus metrics

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.stats.get_prometheus_stats()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_prometheus_stats(request_options=request_options)
        return _response.data
