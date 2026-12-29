

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.candles import Candles
from ..types.pool_statistics import PoolStatistics
from .raw_client import AsyncRawChartsClient, RawChartsClient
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


class ChartsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawChartsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawChartsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawChartsClient
        """
        return self._raw_client

    def tick_types_candles(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetApiChartsV1ResponseItem]:
        """
        Returns all available tick types to use with the markets endpoint.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetApiChartsV1ResponseItem]
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.charts.tick_types_candles()
        """
        _response = self._raw_client.tick_types_candles(request_options=request_options)
        return _response.data

    def markets_candles(
        self,
        tick_type: GetApiChartsV1TickTypeRequestTickType,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[GetApiChartsV1TickTypeResponseItem]:
        """
        Markets available for specified tick type.<br>List of available tick types can be fetched from the tick types endpoint.

        Parameters
        ----------
        tick_type : GetApiChartsV1TickTypeRequestTickType

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetApiChartsV1TickTypeResponseItem]
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern.charts import GetApiChartsV1TickTypeRequestTickType

        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.charts.markets_candles(
            tick_type=GetApiChartsV1TickTypeRequestTickType.SPOT,
        )
        """
        _response = self._raw_client.markets_candles(tick_type, request_options=request_options)
        return _response.data

    def resolutions_candles(
        self,
        tick_type: GetApiChartsV1TickTypeSymbolRequestTickType,
        symbol: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[GetApiChartsV1TickTypeSymbolResponseItem]:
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
        typing.List[GetApiChartsV1TickTypeSymbolResponseItem]
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern.charts import GetApiChartsV1TickTypeSymbolRequestTickType

        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.charts.resolutions_candles(
            tick_type=GetApiChartsV1TickTypeSymbolRequestTickType.SPOT,
            symbol="symbol",
        )
        """
        _response = self._raw_client.resolutions_candles(tick_type, symbol, request_options=request_options)
        return _response.data

    def market_candles_candles(
        self,
        tick_type: GetApiChartsV1TickTypeSymbolResolutionRequestTickType,
        symbol: str,
        resolution: GetApiChartsV1TickTypeSymbolResolutionRequestResolution,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Candles:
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
        Candles
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern.charts import (
            GetApiChartsV1TickTypeSymbolResolutionRequestResolution,
            GetApiChartsV1TickTypeSymbolResolutionRequestTickType,
        )

        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.charts.market_candles_candles(
            tick_type=GetApiChartsV1TickTypeSymbolResolutionRequestTickType.SPOT,
            symbol="symbol",
            resolution=GetApiChartsV1TickTypeSymbolResolutionRequestResolution.ONE_M,
        )
        """
        _response = self._raw_client.market_candles_candles(
            tick_type, symbol, resolution, request_options=request_options
        )
        return _response.data

    def get_liquidity_pool_statistic_anlytics(
        self,
        *,
        since: int,
        interval: int,
        to: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PoolStatistics:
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
        PoolStatistics
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.charts.get_liquidity_pool_statistic_anlytics(
            since=1000000,
            interval=1,
        )
        """
        _response = self._raw_client.get_liquidity_pool_statistic_anlytics(
            since=since, interval=interval, to=to, request_options=request_options
        )
        return _response.data

    def market_analytics_divided_into_time_buckets_anlytics(
        self,
        symbol: str,
        analytics_type: GetApiChartsV1AnalyticsSymbolAnalyticsTypeRequestAnalyticsType,
        *,
        since: int,
        interval: int,
        to: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PoolStatistics:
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
        PoolStatistics
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern.charts import (
            GetApiChartsV1AnalyticsSymbolAnalyticsTypeRequestAnalyticsType,
        )

        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.charts.market_analytics_divided_into_time_buckets_anlytics(
            symbol="symbol",
            analytics_type=GetApiChartsV1AnalyticsSymbolAnalyticsTypeRequestAnalyticsType.OPEN_INTEREST,
            since=1000000,
            interval=1,
        )
        """
        _response = self._raw_client.market_analytics_divided_into_time_buckets_anlytics(
            symbol, analytics_type, since=since, interval=interval, to=to, request_options=request_options
        )
        return _response.data


class AsyncChartsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawChartsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawChartsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawChartsClient
        """
        return self._raw_client

    async def tick_types_candles(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetApiChartsV1ResponseItem]:
        """
        Returns all available tick types to use with the markets endpoint.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetApiChartsV1ResponseItem]
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.charts.tick_types_candles()


        asyncio.run(main())
        """
        _response = await self._raw_client.tick_types_candles(request_options=request_options)
        return _response.data

    async def markets_candles(
        self,
        tick_type: GetApiChartsV1TickTypeRequestTickType,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[GetApiChartsV1TickTypeResponseItem]:
        """
        Markets available for specified tick type.<br>List of available tick types can be fetched from the tick types endpoint.

        Parameters
        ----------
        tick_type : GetApiChartsV1TickTypeRequestTickType

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetApiChartsV1TickTypeResponseItem]
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern.charts import GetApiChartsV1TickTypeRequestTickType

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.charts.markets_candles(
                tick_type=GetApiChartsV1TickTypeRequestTickType.SPOT,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.markets_candles(tick_type, request_options=request_options)
        return _response.data

    async def resolutions_candles(
        self,
        tick_type: GetApiChartsV1TickTypeSymbolRequestTickType,
        symbol: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[GetApiChartsV1TickTypeSymbolResponseItem]:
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
        typing.List[GetApiChartsV1TickTypeSymbolResponseItem]
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern.charts import GetApiChartsV1TickTypeSymbolRequestTickType

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.charts.resolutions_candles(
                tick_type=GetApiChartsV1TickTypeSymbolRequestTickType.SPOT,
                symbol="symbol",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resolutions_candles(tick_type, symbol, request_options=request_options)
        return _response.data

    async def market_candles_candles(
        self,
        tick_type: GetApiChartsV1TickTypeSymbolResolutionRequestTickType,
        symbol: str,
        resolution: GetApiChartsV1TickTypeSymbolResolutionRequestResolution,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Candles:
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
        Candles
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern.charts import (
            GetApiChartsV1TickTypeSymbolResolutionRequestResolution,
            GetApiChartsV1TickTypeSymbolResolutionRequestTickType,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.charts.market_candles_candles(
                tick_type=GetApiChartsV1TickTypeSymbolResolutionRequestTickType.SPOT,
                symbol="symbol",
                resolution=GetApiChartsV1TickTypeSymbolResolutionRequestResolution.ONE_M,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.market_candles_candles(
            tick_type, symbol, resolution, request_options=request_options
        )
        return _response.data

    async def get_liquidity_pool_statistic_anlytics(
        self,
        *,
        since: int,
        interval: int,
        to: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PoolStatistics:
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
        PoolStatistics
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.charts.get_liquidity_pool_statistic_anlytics(
                since=1000000,
                interval=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_liquidity_pool_statistic_anlytics(
            since=since, interval=interval, to=to, request_options=request_options
        )
        return _response.data

    async def market_analytics_divided_into_time_buckets_anlytics(
        self,
        symbol: str,
        analytics_type: GetApiChartsV1AnalyticsSymbolAnalyticsTypeRequestAnalyticsType,
        *,
        since: int,
        interval: int,
        to: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PoolStatistics:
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
        PoolStatistics
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern.charts import (
            GetApiChartsV1AnalyticsSymbolAnalyticsTypeRequestAnalyticsType,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.charts.market_analytics_divided_into_time_buckets_anlytics(
                symbol="symbol",
                analytics_type=GetApiChartsV1AnalyticsSymbolAnalyticsTypeRequestAnalyticsType.OPEN_INTEREST,
                since=1000000,
                interval=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.market_analytics_divided_into_time_buckets_anlytics(
            symbol, analytics_type, since=since, interval=interval, to=to, request_options=request_options
        )
        return _response.data
