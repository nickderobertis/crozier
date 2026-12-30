

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawPerformanceClient, RawPerformanceClient
from .types.get_portfolios_id_performance_time_series_request_interval import (
    GetPortfoliosIdPerformanceTimeSeriesRequestInterval,
)


class PerformanceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPerformanceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPerformanceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPerformanceClient
        """
        return self._raw_client

    def get_performance_metrics_for_a_portfolio(
        self,
        id: str,
        *,
        start_date: dt.date,
        end_date: dt.date,
        include_details: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Get performance metrics for the specified portfolio

        Parameters
        ----------
        id : str
            Portfolio ID

        start_date : dt.date
            Start date for calculation

        end_date : dt.date
            End date for calculation

        include_details : typing.Optional[bool]
            Whether to include detailed results

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful operation

        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.performance.get_performance_metrics_for_a_portfolio(
            id="id",
            start_date=datetime.date.fromisoformat(
                "2023-01-15",
            ),
            end_date=datetime.date.fromisoformat(
                "2023-01-15",
            ),
        )
        """
        _response = self._raw_client.get_performance_metrics_for_a_portfolio(
            id,
            start_date=start_date,
            end_date=end_date,
            include_details=include_details,
            request_options=request_options,
        )
        return _response.data

    def get_time_series_performance_data_for_a_portfolio(
        self,
        id: str,
        *,
        start_date: dt.date,
        end_date: dt.date,
        interval: GetPortfoliosIdPerformanceTimeSeriesRequestInterval,
        include_benchmark: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[typing.Any]:
        """
        Get time-series performance data for the specified portfolio

        Parameters
        ----------
        id : str
            Portfolio ID

        start_date : dt.date
            Start date for the time series

        end_date : dt.date
            End date for the time series

        interval : GetPortfoliosIdPerformanceTimeSeriesRequestInterval
            Time series interval

        include_benchmark : typing.Optional[bool]
            Whether to include benchmark data

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[typing.Any]
            Successful operation

        Examples
        --------
        import datetime

        from fern.performance import GetPortfoliosIdPerformanceTimeSeriesRequestInterval

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.performance.get_time_series_performance_data_for_a_portfolio(
            id="id",
            start_date=datetime.date.fromisoformat(
                "2023-01-15",
            ),
            end_date=datetime.date.fromisoformat(
                "2023-01-15",
            ),
            interval=GetPortfoliosIdPerformanceTimeSeriesRequestInterval.DAILY,
        )
        """
        _response = self._raw_client.get_time_series_performance_data_for_a_portfolio(
            id,
            start_date=start_date,
            end_date=end_date,
            interval=interval,
            include_benchmark=include_benchmark,
            request_options=request_options,
        )
        return _response.data


class AsyncPerformanceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPerformanceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPerformanceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPerformanceClient
        """
        return self._raw_client

    async def get_performance_metrics_for_a_portfolio(
        self,
        id: str,
        *,
        start_date: dt.date,
        end_date: dt.date,
        include_details: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Get performance metrics for the specified portfolio

        Parameters
        ----------
        id : str
            Portfolio ID

        start_date : dt.date
            Start date for calculation

        end_date : dt.date
            End date for calculation

        include_details : typing.Optional[bool]
            Whether to include detailed results

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful operation

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.performance.get_performance_metrics_for_a_portfolio(
                id="id",
                start_date=datetime.date.fromisoformat(
                    "2023-01-15",
                ),
                end_date=datetime.date.fromisoformat(
                    "2023-01-15",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_performance_metrics_for_a_portfolio(
            id,
            start_date=start_date,
            end_date=end_date,
            include_details=include_details,
            request_options=request_options,
        )
        return _response.data

    async def get_time_series_performance_data_for_a_portfolio(
        self,
        id: str,
        *,
        start_date: dt.date,
        end_date: dt.date,
        interval: GetPortfoliosIdPerformanceTimeSeriesRequestInterval,
        include_benchmark: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[typing.Any]:
        """
        Get time-series performance data for the specified portfolio

        Parameters
        ----------
        id : str
            Portfolio ID

        start_date : dt.date
            Start date for the time series

        end_date : dt.date
            End date for the time series

        interval : GetPortfoliosIdPerformanceTimeSeriesRequestInterval
            Time series interval

        include_benchmark : typing.Optional[bool]
            Whether to include benchmark data

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[typing.Any]
            Successful operation

        Examples
        --------
        import asyncio
        import datetime

        from fern.performance import GetPortfoliosIdPerformanceTimeSeriesRequestInterval

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.performance.get_time_series_performance_data_for_a_portfolio(
                id="id",
                start_date=datetime.date.fromisoformat(
                    "2023-01-15",
                ),
                end_date=datetime.date.fromisoformat(
                    "2023-01-15",
                ),
                interval=GetPortfoliosIdPerformanceTimeSeriesRequestInterval.DAILY,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_time_series_performance_data_for_a_portfolio(
            id,
            start_date=start_date,
            end_date=end_date,
            interval=interval,
            include_benchmark=include_benchmark,
            request_options=request_options,
        )
        return _response.data
