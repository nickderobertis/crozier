

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.stats_service_get_online_stats_request_started_at import StatsServiceGetOnlineStatsRequestStartedAt
from ..types.stats_v1online_stats_request_stats_filter import StatsV1OnlineStatsRequestStatsFilter
from ..types.stats_v1online_stats_response import StatsV1OnlineStatsResponse
from ..types.stats_v1player_stats_response import StatsV1PlayerStatsResponse
from .raw_client import AsyncRawStatsserviceClient, RawStatsserviceClient


class StatsserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawStatsserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawStatsserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawStatsserviceClient
        """
        return self._raw_client

    def getonlinestats(
        self,
        *,
        filter: StatsV1OnlineStatsRequestStatsFilter,
        started_at: typing.Optional[StatsServiceGetOnlineStatsRequestStartedAt] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StatsV1OnlineStatsResponse:
        """
        Returns online stats

        Parameters
        ----------
        filter : StatsV1OnlineStatsRequestStatsFilter
            Stats filter. Service will return count sorted by provided filter.

        started_at : typing.Optional[StatsServiceGetOnlineStatsRequestStartedAt]
            Start time for filtering

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatsV1OnlineStatsResponse
            Success

        Examples
        --------
        from fern import FernApi, StatsV1OnlineStatsRequestStatsFilter

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.statsservice.getonlinestats(
            filter=StatsV1OnlineStatsRequestStatsFilter.UNSPECIFIED,
        )
        """
        _response = self._raw_client.getonlinestats(
            filter=filter, started_at=started_at, request_options=request_options
        )
        return _response.data

    def getplayerstats(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StatsV1PlayerStatsResponse:
        """
        Returns player stats

        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatsV1PlayerStatsResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.statsservice.getplayerstats(
            name="name",
        )
        """
        _response = self._raw_client.getplayerstats(name, request_options=request_options)
        return _response.data


class AsyncStatsserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawStatsserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawStatsserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawStatsserviceClient
        """
        return self._raw_client

    async def getonlinestats(
        self,
        *,
        filter: StatsV1OnlineStatsRequestStatsFilter,
        started_at: typing.Optional[StatsServiceGetOnlineStatsRequestStartedAt] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StatsV1OnlineStatsResponse:
        """
        Returns online stats

        Parameters
        ----------
        filter : StatsV1OnlineStatsRequestStatsFilter
            Stats filter. Service will return count sorted by provided filter.

        started_at : typing.Optional[StatsServiceGetOnlineStatsRequestStartedAt]
            Start time for filtering

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatsV1OnlineStatsResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, StatsV1OnlineStatsRequestStatsFilter

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.statsservice.getonlinestats(
                filter=StatsV1OnlineStatsRequestStatsFilter.UNSPECIFIED,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.getonlinestats(
            filter=filter, started_at=started_at, request_options=request_options
        )
        return _response.data

    async def getplayerstats(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StatsV1PlayerStatsResponse:
        """
        Returns player stats

        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StatsV1PlayerStatsResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.statsservice.getplayerstats(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.getplayerstats(name, request_options=request_options)
        return _response.data
