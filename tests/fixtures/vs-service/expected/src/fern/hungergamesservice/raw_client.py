

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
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
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawHungergamesserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def listleaderboard(
        self, *, limit: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[HungergamesV1ListLeaderboardResponse]:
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
        HttpResponse[HungergamesV1ListLeaderboardResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/hungergames/leaderboard",
            method="GET",
            params={
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HungergamesV1ListLeaderboardResponse,
                    parse_obj_as(
                        type_=HungergamesV1ListLeaderboardResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def recordmatch(
        self,
        *,
        players: typing.Sequence[HungergamesV1PlayerMatchResult],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[HungergamesV1RecordMatchResponse]:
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
        HttpResponse[HungergamesV1RecordMatchResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/hungergames/match",
            method="POST",
            json={
                "players": convert_and_respect_annotation_metadata(
                    object_=players, annotation=typing.Sequence[HungergamesV1PlayerMatchResult], direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HungergamesV1RecordMatchResponse,
                    parse_obj_as(
                        type_=HungergamesV1RecordMatchResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def createseason(
        self, *, request: HungergamesV1CreateSeasonRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[HungergamesV1CreateSeasonResponse]:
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
        HttpResponse[HungergamesV1CreateSeasonResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/hungergames/season",
            method="POST",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HungergamesV1CreateSeasonResponse,
                    parse_obj_as(
                        type_=HungergamesV1CreateSeasonResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def resetseason(
        self,
        *,
        rewards: typing.Optional[typing.Sequence[HungergamesV1SeasonReward]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[HungergamesV1ResetSeasonResponse]:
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
        HttpResponse[HungergamesV1ResetSeasonResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/hungergames/season/reset",
            method="POST",
            json={
                "rewards": convert_and_respect_annotation_metadata(
                    object_=rewards, annotation=typing.Sequence[HungergamesV1SeasonReward], direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HungergamesV1ResetSeasonResponse,
                    parse_obj_as(
                        type_=HungergamesV1ResetSeasonResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def listseasons(
        self,
        *,
        next: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[HungergamesV1ListSeasonsResponse]:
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
        HttpResponse[HungergamesV1ListSeasonsResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/hungergames/seasons",
            method="GET",
            params={
                "next": next,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HungergamesV1ListSeasonsResponse,
                    parse_obj_as(
                        type_=HungergamesV1ListSeasonsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def getseasonleaderboard(
        self, season_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[HungergamesV1GetSeasonLeaderboardResponse]:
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
        HttpResponse[HungergamesV1GetSeasonLeaderboardResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/hungergames/seasons/{encode_path_param(season_id)}/leaderboard",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HungergamesV1GetSeasonLeaderboardResponse,
                    parse_obj_as(
                        type_=HungergamesV1GetSeasonLeaderboardResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def getplayerstats(
        self, season_id: str, player_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[HungergamesV1GetPlayerStatsResponse]:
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
        HttpResponse[HungergamesV1GetPlayerStatsResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/hungergames/seasons/{encode_path_param(season_id)}/players/{encode_path_param(player_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HungergamesV1GetPlayerStatsResponse,
                    parse_obj_as(
                        type_=HungergamesV1GetPlayerStatsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawHungergamesserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def listleaderboard(
        self, *, limit: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[HungergamesV1ListLeaderboardResponse]:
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
        AsyncHttpResponse[HungergamesV1ListLeaderboardResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/hungergames/leaderboard",
            method="GET",
            params={
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HungergamesV1ListLeaderboardResponse,
                    parse_obj_as(
                        type_=HungergamesV1ListLeaderboardResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def recordmatch(
        self,
        *,
        players: typing.Sequence[HungergamesV1PlayerMatchResult],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[HungergamesV1RecordMatchResponse]:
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
        AsyncHttpResponse[HungergamesV1RecordMatchResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/hungergames/match",
            method="POST",
            json={
                "players": convert_and_respect_annotation_metadata(
                    object_=players, annotation=typing.Sequence[HungergamesV1PlayerMatchResult], direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HungergamesV1RecordMatchResponse,
                    parse_obj_as(
                        type_=HungergamesV1RecordMatchResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def createseason(
        self, *, request: HungergamesV1CreateSeasonRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[HungergamesV1CreateSeasonResponse]:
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
        AsyncHttpResponse[HungergamesV1CreateSeasonResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/hungergames/season",
            method="POST",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HungergamesV1CreateSeasonResponse,
                    parse_obj_as(
                        type_=HungergamesV1CreateSeasonResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def resetseason(
        self,
        *,
        rewards: typing.Optional[typing.Sequence[HungergamesV1SeasonReward]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[HungergamesV1ResetSeasonResponse]:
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
        AsyncHttpResponse[HungergamesV1ResetSeasonResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/hungergames/season/reset",
            method="POST",
            json={
                "rewards": convert_and_respect_annotation_metadata(
                    object_=rewards, annotation=typing.Sequence[HungergamesV1SeasonReward], direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HungergamesV1ResetSeasonResponse,
                    parse_obj_as(
                        type_=HungergamesV1ResetSeasonResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def listseasons(
        self,
        *,
        next: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[HungergamesV1ListSeasonsResponse]:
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
        AsyncHttpResponse[HungergamesV1ListSeasonsResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/hungergames/seasons",
            method="GET",
            params={
                "next": next,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HungergamesV1ListSeasonsResponse,
                    parse_obj_as(
                        type_=HungergamesV1ListSeasonsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def getseasonleaderboard(
        self, season_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[HungergamesV1GetSeasonLeaderboardResponse]:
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
        AsyncHttpResponse[HungergamesV1GetSeasonLeaderboardResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/hungergames/seasons/{encode_path_param(season_id)}/leaderboard",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HungergamesV1GetSeasonLeaderboardResponse,
                    parse_obj_as(
                        type_=HungergamesV1GetSeasonLeaderboardResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def getplayerstats(
        self, season_id: str, player_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[HungergamesV1GetPlayerStatsResponse]:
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
        AsyncHttpResponse[HungergamesV1GetPlayerStatsResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/hungergames/seasons/{encode_path_param(season_id)}/players/{encode_path_param(player_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HungergamesV1GetPlayerStatsResponse,
                    parse_obj_as(
                        type_=HungergamesV1GetPlayerStatsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
