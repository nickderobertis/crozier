

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.stats_service_get_online_stats_request_started_at import StatsServiceGetOnlineStatsRequestStartedAt
from ..types.stats_v1online_stats_request_stats_filter import StatsV1OnlineStatsRequestStatsFilter
from ..types.stats_v1online_stats_response import StatsV1OnlineStatsResponse
from ..types.stats_v1player_stats_response import StatsV1PlayerStatsResponse
from pydantic import ValidationError


class RawStatsserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def getonlinestats(
        self,
        *,
        filter: StatsV1OnlineStatsRequestStatsFilter,
        started_at: typing.Optional[StatsServiceGetOnlineStatsRequestStartedAt] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[StatsV1OnlineStatsResponse]:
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
        HttpResponse[StatsV1OnlineStatsResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/stats",
            method="GET",
            params={
                "filter": filter,
                "started_at": started_at,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    StatsV1OnlineStatsResponse,
                    parse_obj_as(
                        type_=StatsV1OnlineStatsResponse,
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
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[StatsV1PlayerStatsResponse]:
        """
        Returns player stats

        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[StatsV1PlayerStatsResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}/stats",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    StatsV1PlayerStatsResponse,
                    parse_obj_as(
                        type_=StatsV1PlayerStatsResponse,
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


class AsyncRawStatsserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def getonlinestats(
        self,
        *,
        filter: StatsV1OnlineStatsRequestStatsFilter,
        started_at: typing.Optional[StatsServiceGetOnlineStatsRequestStartedAt] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[StatsV1OnlineStatsResponse]:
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
        AsyncHttpResponse[StatsV1OnlineStatsResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/stats",
            method="GET",
            params={
                "filter": filter,
                "started_at": started_at,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    StatsV1OnlineStatsResponse,
                    parse_obj_as(
                        type_=StatsV1OnlineStatsResponse,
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
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[StatsV1PlayerStatsResponse]:
        """
        Returns player stats

        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[StatsV1PlayerStatsResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/{encode_path_param(name)}/stats",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    StatsV1PlayerStatsResponse,
                    parse_obj_as(
                        type_=StatsV1PlayerStatsResponse,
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
