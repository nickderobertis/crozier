

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.leaderboard_v1leaderboard_request_leaderboard_filter import (
    LeaderboardV1LeaderboardRequestLeaderboardFilter,
)
from ..types.leaderboard_v1leaderboard_response import LeaderboardV1LeaderboardResponse
from pydantic import ValidationError


class RawLeaderboardserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def listentries(
        self,
        *,
        filter: LeaderboardV1LeaderboardRequestLeaderboardFilter,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[LeaderboardV1LeaderboardResponse]:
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
        HttpResponse[LeaderboardV1LeaderboardResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/leaderboard",
            method="GET",
            params={
                "filter": filter,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LeaderboardV1LeaderboardResponse,
                    parse_obj_as(
                        type_=LeaderboardV1LeaderboardResponse,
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


class AsyncRawLeaderboardserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def listentries(
        self,
        *,
        filter: LeaderboardV1LeaderboardRequestLeaderboardFilter,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[LeaderboardV1LeaderboardResponse]:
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
        AsyncHttpResponse[LeaderboardV1LeaderboardResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/leaderboard",
            method="GET",
            params={
                "filter": filter,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LeaderboardV1LeaderboardResponse,
                    parse_obj_as(
                        type_=LeaderboardV1LeaderboardResponse,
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
