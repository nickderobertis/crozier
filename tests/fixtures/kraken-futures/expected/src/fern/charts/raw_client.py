

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.not_found_error import NotFoundError
from ..types.candles import Candles
from ..types.error_response import ErrorResponse
from ..types.pool_statistics import PoolStatistics
from .types.get_api_charts_v1analytics_symbol_analytics_type_request_analytics_type import (
    GetApiChartsV1AnalyticsSymbolAnalyticsTypeRequestAnalyticsType,
)
from .types.get_api_charts_v1response_item import GetApiChartsV1ResponseItem
from .types.get_api_charts_v1tick_type_request_tick_type import GetApiChartsV1TickTypeRequestTickType
from .types.get_api_charts_v1tick_type_response_item import GetApiChartsV1TickTypeResponseItem
from .types.get_api_charts_v1tick_type_symbol_request_tick_type import GetApiChartsV1TickTypeSymbolRequestTickType
from .types.get_api_charts_v1tick_type_symbol_resolution_request_resolution import (
    GetApiChartsV1TickTypeSymbolResolutionRequestResolution,
)
from .types.get_api_charts_v1tick_type_symbol_resolution_request_tick_type import (
    GetApiChartsV1TickTypeSymbolResolutionRequestTickType,
)
from .types.get_api_charts_v1tick_type_symbol_response_item import GetApiChartsV1TickTypeSymbolResponseItem
from pydantic import ValidationError


class RawChartsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def tick_types_candles(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[GetApiChartsV1ResponseItem]]:
        """
        Returns all available tick types to use with the markets endpoint.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[GetApiChartsV1ResponseItem]]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/charts/v1/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[GetApiChartsV1ResponseItem],
                    parse_obj_as(
                        type_=typing.List[GetApiChartsV1ResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def markets_candles(
        self,
        tick_type: GetApiChartsV1TickTypeRequestTickType,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[GetApiChartsV1TickTypeResponseItem]]:
        """
        Markets available for specified tick type.<br>List of available tick types can be fetched from the tick types endpoint.

        Parameters
        ----------
        tick_type : GetApiChartsV1TickTypeRequestTickType

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[GetApiChartsV1TickTypeResponseItem]]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/charts/v1/{encode_path_param(tick_type)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[GetApiChartsV1TickTypeResponseItem],
                    parse_obj_as(
                        type_=typing.List[GetApiChartsV1TickTypeResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def resolutions_candles(
        self,
        tick_type: GetApiChartsV1TickTypeSymbolRequestTickType,
        symbol: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[GetApiChartsV1TickTypeSymbolResponseItem]]:
        """
        Candle resolutions available for specified tick type and market.<br>List of available tick types can be fetched from the tick types endpoint. List of available markets can be fetched from the markets endpoint.

        Parameters
        ----------
        tick_type : GetApiChartsV1TickTypeSymbolRequestTickType

        symbol : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[GetApiChartsV1TickTypeSymbolResponseItem]]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/charts/v1/{encode_path_param(tick_type)}/{encode_path_param(symbol)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[GetApiChartsV1TickTypeSymbolResponseItem],
                    parse_obj_as(
                        type_=typing.List[GetApiChartsV1TickTypeSymbolResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def market_candles_candles(
        self,
        tick_type: GetApiChartsV1TickTypeSymbolResolutionRequestTickType,
        symbol: str,
        resolution: GetApiChartsV1TickTypeSymbolResolutionRequestResolution,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Candles]:
        """
        Candles for specified tick type, market, and resolution.<br>List of available tick types can be fetched from the tick types endpoint. List of available markets can be fetched from the markets endpoint. List of available resolutions can be fetched from the resolutions endpoint.

        Parameters
        ----------
        tick_type : GetApiChartsV1TickTypeSymbolResolutionRequestTickType

        symbol : str

        resolution : GetApiChartsV1TickTypeSymbolResolutionRequestResolution

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Candles]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/charts/v1/{encode_path_param(tick_type)}/{encode_path_param(symbol)}/{encode_path_param(resolution)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Candles,
                    parse_obj_as(
                        type_=Candles,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_liquidity_pool_statistic_anlytics(
        self,
        *,
        since: int,
        interval: int,
        to: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PoolStatistics]:
        """
        Parameters
        ----------
        since : int
            Epoch time in seconds.

        interval : int
            Resolution in seconds.

        to : typing.Optional[int]
            Epoch time in seconds, default is now.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PoolStatistics]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/charts/v1/analytics/liquidity-pool",
            method="GET",
            params={
                "since": since,
                "interval": interval,
                "to": to,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PoolStatistics,
                    parse_obj_as(
                        type_=PoolStatistics,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def market_analytics_divided_into_time_buckets_anlytics(
        self,
        symbol: str,
        analytics_type: GetApiChartsV1AnalyticsSymbolAnalyticsTypeRequestAnalyticsType,
        *,
        since: int,
        interval: int,
        to: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PoolStatistics]:
        """
        Parameters
        ----------
        symbol : str
            Market symbol

        analytics_type : GetApiChartsV1AnalyticsSymbolAnalyticsTypeRequestAnalyticsType
            Type of analytics

        since : int
            Epoch time in seconds

        interval : int
            Resolution in seconds

        to : typing.Optional[int]
            Epoch time in seconds, default now

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PoolStatistics]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/charts/v1/analytics/{encode_path_param(symbol)}/{encode_path_param(analytics_type)}",
            method="GET",
            params={
                "since": since,
                "interval": interval,
                "to": to,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PoolStatistics,
                    parse_obj_as(
                        type_=PoolStatistics,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawChartsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def tick_types_candles(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[GetApiChartsV1ResponseItem]]:
        """
        Returns all available tick types to use with the markets endpoint.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[GetApiChartsV1ResponseItem]]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/charts/v1/",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[GetApiChartsV1ResponseItem],
                    parse_obj_as(
                        type_=typing.List[GetApiChartsV1ResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def markets_candles(
        self,
        tick_type: GetApiChartsV1TickTypeRequestTickType,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[GetApiChartsV1TickTypeResponseItem]]:
        """
        Markets available for specified tick type.<br>List of available tick types can be fetched from the tick types endpoint.

        Parameters
        ----------
        tick_type : GetApiChartsV1TickTypeRequestTickType

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[GetApiChartsV1TickTypeResponseItem]]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/charts/v1/{encode_path_param(tick_type)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[GetApiChartsV1TickTypeResponseItem],
                    parse_obj_as(
                        type_=typing.List[GetApiChartsV1TickTypeResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def resolutions_candles(
        self,
        tick_type: GetApiChartsV1TickTypeSymbolRequestTickType,
        symbol: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[GetApiChartsV1TickTypeSymbolResponseItem]]:
        """
        Candle resolutions available for specified tick type and market.<br>List of available tick types can be fetched from the tick types endpoint. List of available markets can be fetched from the markets endpoint.

        Parameters
        ----------
        tick_type : GetApiChartsV1TickTypeSymbolRequestTickType

        symbol : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[GetApiChartsV1TickTypeSymbolResponseItem]]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/charts/v1/{encode_path_param(tick_type)}/{encode_path_param(symbol)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[GetApiChartsV1TickTypeSymbolResponseItem],
                    parse_obj_as(
                        type_=typing.List[GetApiChartsV1TickTypeSymbolResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def market_candles_candles(
        self,
        tick_type: GetApiChartsV1TickTypeSymbolResolutionRequestTickType,
        symbol: str,
        resolution: GetApiChartsV1TickTypeSymbolResolutionRequestResolution,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Candles]:
        """
        Candles for specified tick type, market, and resolution.<br>List of available tick types can be fetched from the tick types endpoint. List of available markets can be fetched from the markets endpoint. List of available resolutions can be fetched from the resolutions endpoint.

        Parameters
        ----------
        tick_type : GetApiChartsV1TickTypeSymbolResolutionRequestTickType

        symbol : str

        resolution : GetApiChartsV1TickTypeSymbolResolutionRequestResolution

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Candles]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/charts/v1/{encode_path_param(tick_type)}/{encode_path_param(symbol)}/{encode_path_param(resolution)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Candles,
                    parse_obj_as(
                        type_=Candles,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_liquidity_pool_statistic_anlytics(
        self,
        *,
        since: int,
        interval: int,
        to: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PoolStatistics]:
        """
        Parameters
        ----------
        since : int
            Epoch time in seconds.

        interval : int
            Resolution in seconds.

        to : typing.Optional[int]
            Epoch time in seconds, default is now.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PoolStatistics]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/charts/v1/analytics/liquidity-pool",
            method="GET",
            params={
                "since": since,
                "interval": interval,
                "to": to,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PoolStatistics,
                    parse_obj_as(
                        type_=PoolStatistics,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def market_analytics_divided_into_time_buckets_anlytics(
        self,
        symbol: str,
        analytics_type: GetApiChartsV1AnalyticsSymbolAnalyticsTypeRequestAnalyticsType,
        *,
        since: int,
        interval: int,
        to: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PoolStatistics]:
        """
        Parameters
        ----------
        symbol : str
            Market symbol

        analytics_type : GetApiChartsV1AnalyticsSymbolAnalyticsTypeRequestAnalyticsType
            Type of analytics

        since : int
            Epoch time in seconds

        interval : int
            Resolution in seconds

        to : typing.Optional[int]
            Epoch time in seconds, default now

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PoolStatistics]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/charts/v1/analytics/{encode_path_param(symbol)}/{encode_path_param(analytics_type)}",
            method="GET",
            params={
                "since": since,
                "interval": interval,
                "to": to,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PoolStatistics,
                    parse_obj_as(
                        type_=PoolStatistics,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
