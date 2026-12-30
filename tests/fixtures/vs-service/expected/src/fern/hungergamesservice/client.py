

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.hungergames_v1create_season_request import HungergamesV1CreateSeasonRequest
from ..types.hungergames_v1create_season_response import HungergamesV1CreateSeasonResponse
from ..types.hungergames_v1get_player_stats_response import HungergamesV1GetPlayerStatsResponse
from ..types.hungergames_v1get_season_leaderboard_response import HungergamesV1GetSeasonLeaderboardResponse
from ..types.hungergames_v1list_leaderboard_response import HungergamesV1ListLeaderboardResponse
from ..types.hungergames_v1list_seasons_response import HungergamesV1ListSeasonsResponse
from ..types.hungergames_v1player_match_result import HungergamesV1PlayerMatchResult
from ..types.hungergames_v1record_match_response import HungergamesV1RecordMatchResponse
from ..types.hungergames_v1reset_season_response import HungergamesV1ResetSeasonResponse
from ..types.hungergames_v1season_reward import HungergamesV1SeasonReward
from .raw_client import AsyncRawHungergamesserviceClient, RawHungergamesserviceClient


OMIT = typing.cast(typing.Any, ...)


class HungergamesserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawHungergamesserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawHungergamesserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawHungergamesserviceClient
        """
        return self._raw_client

    def listleaderboard(
        self, *, limit: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HungergamesV1ListLeaderboardResponse:
        """
        Returns the current season leaderboard sorted by ELO descending.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        limit : typing.Optional[int]
            Maximum number of entries. Defaults to 25.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HungergamesV1ListLeaderboardResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.hungergamesservice.listleaderboard()
        """
        _response = self._raw_client.listleaderboard(limit=limit, request_options=request_options)
        return _response.data

    def recordmatch(
        self,
        *,
        players: typing.Sequence[HungergamesV1PlayerMatchResult],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HungergamesV1RecordMatchResponse:
        """
        Records a match result and recalculates ELO for all participants.

         Requires an active season.

         Errors:
           - INVALID_ARGUMENT (400): fewer than 2 players, duplicate places, or no active season
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        players : typing.Sequence[HungergamesV1PlayerMatchResult]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HungergamesV1RecordMatchResponse
            Success

        Examples
        --------
        from fern import FernApi, HungergamesV1PlayerMatchResult

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.hungergamesservice.recordmatch(
            players=[
                HungergamesV1PlayerMatchResult(
                    player_id="player_id",
                    player_name="player_name",
                    place=1,
                )
            ],
        )
        """
        _response = self._raw_client.recordmatch(players=players, request_options=request_options)
        return _response.data

    def createseason(
        self, *, request: HungergamesV1CreateSeasonRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> HungergamesV1CreateSeasonResponse:
        """
        Creates a new season. Fails if a season is already active.

         Errors:
           - ALREADY_EXISTS (409): active season already exists
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        request : HungergamesV1CreateSeasonRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HungergamesV1CreateSeasonResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.hungergamesservice.createseason(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.createseason(request=request, request_options=request_options)
        return _response.data

    def resetseason(
        self,
        *,
        rewards: typing.Optional[typing.Sequence[HungergamesV1SeasonReward]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HungergamesV1ResetSeasonResponse:
        """
        Distributes season rewards to top-N players and closes the current season.

         Archives the leaderboard. Does NOT create a new season.

         Errors:
           - NOT_FOUND (404): no active season
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        rewards : typing.Optional[typing.Sequence[HungergamesV1SeasonReward]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HungergamesV1ResetSeasonResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.hungergamesservice.resetseason()
        """
        _response = self._raw_client.resetseason(rewards=rewards, request_options=request_options)
        return _response.data

    def listseasons(
        self,
        *,
        next: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HungergamesV1ListSeasonsResponse:
        """
        Returns a paginated list of all seasons, newest first.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        next : typing.Optional[str]
            Cursor from a previous response for pagination.

        limit : typing.Optional[int]
            Maximum number of seasons. Defaults to 20.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HungergamesV1ListSeasonsResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.hungergamesservice.listseasons()
        """
        _response = self._raw_client.listseasons(next=next, limit=limit, request_options=request_options)
        return _response.data

    def getseasonleaderboard(
        self, season_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HungergamesV1GetSeasonLeaderboardResponse:
        """
        Returns the top 10 archived results for a specific past season.

         Errors:
           - NOT_FOUND (404): season not found
           - INTERNAL (500): database failure

        Parameters
        ----------
        season_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HungergamesV1GetSeasonLeaderboardResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.hungergamesservice.getseasonleaderboard(
            season_id="season_id",
        )
        """
        _response = self._raw_client.getseasonleaderboard(season_id, request_options=request_options)
        return _response.data

    def getplayerstats(
        self, season_id: str, player_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HungergamesV1GetPlayerStatsResponse:
        """
        Returns a player's stats for a specific season.

         For an active season returns current live stats (rank = 0).
         For a completed season returns the archived result including rank and reward.

         Errors:
           - NOT_FOUND (404): season or player stats not found
           - INTERNAL (500): database failure

        Parameters
        ----------
        season_id : str

        player_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HungergamesV1GetPlayerStatsResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.hungergamesservice.getplayerstats(
            season_id="season_id",
            player_id="player_id",
        )
        """
        _response = self._raw_client.getplayerstats(season_id, player_id, request_options=request_options)
        return _response.data


class AsyncHungergamesserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawHungergamesserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawHungergamesserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawHungergamesserviceClient
        """
        return self._raw_client

    async def listleaderboard(
        self, *, limit: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HungergamesV1ListLeaderboardResponse:
        """
        Returns the current season leaderboard sorted by ELO descending.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        limit : typing.Optional[int]
            Maximum number of entries. Defaults to 25.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HungergamesV1ListLeaderboardResponse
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
            await client.hungergamesservice.listleaderboard()


        asyncio.run(main())
        """
        _response = await self._raw_client.listleaderboard(limit=limit, request_options=request_options)
        return _response.data

    async def recordmatch(
        self,
        *,
        players: typing.Sequence[HungergamesV1PlayerMatchResult],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HungergamesV1RecordMatchResponse:
        """
        Records a match result and recalculates ELO for all participants.

         Requires an active season.

         Errors:
           - INVALID_ARGUMENT (400): fewer than 2 players, duplicate places, or no active season
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        players : typing.Sequence[HungergamesV1PlayerMatchResult]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HungergamesV1RecordMatchResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, HungergamesV1PlayerMatchResult

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.hungergamesservice.recordmatch(
                players=[
                    HungergamesV1PlayerMatchResult(
                        player_id="player_id",
                        player_name="player_name",
                        place=1,
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.recordmatch(players=players, request_options=request_options)
        return _response.data

    async def createseason(
        self, *, request: HungergamesV1CreateSeasonRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> HungergamesV1CreateSeasonResponse:
        """
        Creates a new season. Fails if a season is already active.

         Errors:
           - ALREADY_EXISTS (409): active season already exists
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        request : HungergamesV1CreateSeasonRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HungergamesV1CreateSeasonResponse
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
            await client.hungergamesservice.createseason(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.createseason(request=request, request_options=request_options)
        return _response.data

    async def resetseason(
        self,
        *,
        rewards: typing.Optional[typing.Sequence[HungergamesV1SeasonReward]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HungergamesV1ResetSeasonResponse:
        """
        Distributes season rewards to top-N players and closes the current season.

         Archives the leaderboard. Does NOT create a new season.

         Errors:
           - NOT_FOUND (404): no active season
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        rewards : typing.Optional[typing.Sequence[HungergamesV1SeasonReward]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HungergamesV1ResetSeasonResponse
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
            await client.hungergamesservice.resetseason()


        asyncio.run(main())
        """
        _response = await self._raw_client.resetseason(rewards=rewards, request_options=request_options)
        return _response.data

    async def listseasons(
        self,
        *,
        next: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HungergamesV1ListSeasonsResponse:
        """
        Returns a paginated list of all seasons, newest first.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        next : typing.Optional[str]
            Cursor from a previous response for pagination.

        limit : typing.Optional[int]
            Maximum number of seasons. Defaults to 20.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HungergamesV1ListSeasonsResponse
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
            await client.hungergamesservice.listseasons()


        asyncio.run(main())
        """
        _response = await self._raw_client.listseasons(next=next, limit=limit, request_options=request_options)
        return _response.data

    async def getseasonleaderboard(
        self, season_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HungergamesV1GetSeasonLeaderboardResponse:
        """
        Returns the top 10 archived results for a specific past season.

         Errors:
           - NOT_FOUND (404): season not found
           - INTERNAL (500): database failure

        Parameters
        ----------
        season_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HungergamesV1GetSeasonLeaderboardResponse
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
            await client.hungergamesservice.getseasonleaderboard(
                season_id="season_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.getseasonleaderboard(season_id, request_options=request_options)
        return _response.data

    async def getplayerstats(
        self, season_id: str, player_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HungergamesV1GetPlayerStatsResponse:
        """
        Returns a player's stats for a specific season.

         For an active season returns current live stats (rank = 0).
         For a completed season returns the archived result including rank and reward.

         Errors:
           - NOT_FOUND (404): season or player stats not found
           - INTERNAL (500): database failure

        Parameters
        ----------
        season_id : str

        player_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HungergamesV1GetPlayerStatsResponse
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
            await client.hungergamesservice.getplayerstats(
                season_id="season_id",
                player_id="player_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.getplayerstats(season_id, player_id, request_options=request_options)
        return _response.data
