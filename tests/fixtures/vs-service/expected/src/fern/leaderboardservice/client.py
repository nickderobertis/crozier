

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.leaderboard_v1leaderboard_request_leaderboard_filter import (
    LeaderboardV1LeaderboardRequestLeaderboardFilter,
)
from ..types.leaderboard_v1leaderboard_response import LeaderboardV1LeaderboardResponse
from .raw_client import AsyncRawLeaderboardserviceClient, RawLeaderboardserviceClient


class LeaderboardserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawLeaderboardserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawLeaderboardserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawLeaderboardserviceClient
        """
        return self._raw_client

    def listentries(
        self,
        *,
        filter: LeaderboardV1LeaderboardRequestLeaderboardFilter,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LeaderboardV1LeaderboardResponse:
        """
        List leaderboard entries sorted by the specified filter.

         Defaults to 25 entries if limit is not specified.

         Errors:
           - INVALID_ARGUMENT (400): unknown filter value
           - INTERNAL (500): database failure

        Parameters
        ----------
        filter : LeaderboardV1LeaderboardRequestLeaderboardFilter
            Leaderboard filter. Service will return entries sorted by provided filter.

        limit : typing.Optional[int]
            The maximum number of entries to return.
             If unspecified, 25 entry will be returned.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LeaderboardV1LeaderboardResponse
            Success

        Examples
        --------
        from fern import FernApi, LeaderboardV1LeaderboardRequestLeaderboardFilter

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.leaderboardservice.listentries(
            filter=LeaderboardV1LeaderboardRequestLeaderboardFilter.LEADERBOARD_FILTER_DEATHS,
        )
        """
        _response = self._raw_client.listentries(filter=filter, limit=limit, request_options=request_options)
        return _response.data


class AsyncLeaderboardserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawLeaderboardserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawLeaderboardserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawLeaderboardserviceClient
        """
        return self._raw_client

    async def listentries(
        self,
        *,
        filter: LeaderboardV1LeaderboardRequestLeaderboardFilter,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LeaderboardV1LeaderboardResponse:
        """
        List leaderboard entries sorted by the specified filter.

         Defaults to 25 entries if limit is not specified.

         Errors:
           - INVALID_ARGUMENT (400): unknown filter value
           - INTERNAL (500): database failure

        Parameters
        ----------
        filter : LeaderboardV1LeaderboardRequestLeaderboardFilter
            Leaderboard filter. Service will return entries sorted by provided filter.

        limit : typing.Optional[int]
            The maximum number of entries to return.
             If unspecified, 25 entry will be returned.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LeaderboardV1LeaderboardResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, LeaderboardV1LeaderboardRequestLeaderboardFilter

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.leaderboardservice.listentries(
                filter=LeaderboardV1LeaderboardRequestLeaderboardFilter.LEADERBOARD_FILTER_DEATHS,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.listentries(filter=filter, limit=limit, request_options=request_options)
        return _response.data
