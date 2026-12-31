

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.stats_response import StatsResponse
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

    def privacy_matrix_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> StatsResponse:
        """
        Powers the dashboard severity/category heatmap.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatsResponse
            Matrix data.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.stats.privacy_matrix_stats()
        """
        _response = self._raw_client.privacy_matrix_stats(request_options=request_options)
        return _response.data

    def radar_chart_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> StatsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatsResponse
            Radar overlay data.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.stats.radar_chart_stats()
        """
        _response = self._raw_client.radar_chart_stats(request_options=request_options)
        return _response.data

    def timeline_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> StatsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatsResponse
            Timeline buckets and counts.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.stats.timeline_stats()
        """
        _response = self._raw_client.timeline_stats(request_options=request_options)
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

    async def privacy_matrix_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> StatsResponse:
        """
        Powers the dashboard severity/category heatmap.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatsResponse
            Matrix data.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.stats.privacy_matrix_stats()


        asyncio.run(main())
        """
        _response = await self._raw_client.privacy_matrix_stats(request_options=request_options)
        return _response.data

    async def radar_chart_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> StatsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatsResponse
            Radar overlay data.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.stats.radar_chart_stats()


        asyncio.run(main())
        """
        _response = await self._raw_client.radar_chart_stats(request_options=request_options)
        return _response.data

    async def timeline_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> StatsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatsResponse
            Timeline buckets and counts.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.stats.timeline_stats()


        asyncio.run(main())
        """
        _response = await self._raw_client.timeline_stats(request_options=request_options)
        return _response.data
